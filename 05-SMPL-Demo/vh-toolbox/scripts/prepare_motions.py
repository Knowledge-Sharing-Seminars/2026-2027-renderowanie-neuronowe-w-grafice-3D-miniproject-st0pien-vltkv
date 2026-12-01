"""Convert selected AMASS (ACCAD) motion clips into the format used by the SMPL demo.

Works with the SMPL-X G and the SMPL+H G downloads: only the first 22 body joints are used.

For every clip, a .npz file is written to the `motions/` folder with:
  poses  [T, 24, 3]  SMPL joint rotations in axis-angle form (joint 0 = rotation of the whole body), 30 frames per second
  lift   [T]         height of the feet above the floor [m] (> 0 during jumps and runs)
  name   motion name shown in the demo

What is done:
  * AMASS has the Z axis up and the demo has the Y axis up, so the body rotation is converted.
  * The initial body direction is set to face the camera and horizontal translation is dropped (the motion plays "in place").
  * Joints 22 and 23 (SMPL hands) stay at zero, because AMASS has fingers and SMPL does not.
  * About fifteen transition frames from the last pose back to the first are appended, so the loop does not "jump".

Usage:
    python scripts/prepare_motions.py path/to/ACCAD/ACCAD
AMASS recordings have their own licence (non-commercial use), so do not share the `motions/` folder.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import viser.transforms as tf

from vh import SMPLModel, forward

SO3 = tf.SO3
ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "motions"
MODEL_DIR = ROOT / "models"
FPS_OUT = 30
BLEND_FRAMES = 15  # transition frames from the end of the motion back to its start

# (sequence number, name in the demo, file relative to the ACCAD/ACCAD folder).
# The SMPL+H G download names files `*_poses.npz`, the SMPL-X G download `*_stageii.npz`;
# both are looked up by their common stem.
CLIPS = [
    ("01", "Walk", "Female1Walking_c3d/B3 - walk1"),
    ("02", "Run", "Female1Running_c3d/C3 - Run"),
    ("03", "Run and jump", "Female1Running_c3d/C20 -  run to jump to walk"),
    ("04", "Hop", "Female1Walking_c3d/B17 - walk to hop to walk1"),
    ("05", "Skip", "Female1Walking_c3d/B27 -skip to walk1"),
    ("06", "Squat", "Female1General_c3d/A7 - crouch"),
    ("07", "Gestures", "Female1Gestures_c3d/D3 - Conversation Gestures"),
    ("08", "Cartwheel", "Female1Gestures_c3d/D6- CartWheel"),
]


MAX_SECONDS = {"Gestures": 15.0}  # recordings that are too long are cut to their beginning


def as_str(x) -> str:
    x = np.asarray(x)
    x = x.item() if x.ndim == 0 else x
    return x.decode() if isinstance(x, bytes) else str(x)


def find_clip(accad_dir: Path, stem: str) -> Path | None:
    for suffix in ("_poses.npz", "_stageii.npz"):
        path = accad_dir / f"{stem}{suffix}"
        if path.exists():
            return path
    return None


def convert(path: Path, models: dict, max_seconds: float | None = None) -> tuple[np.ndarray, np.ndarray]:
    d = np.load(path, allow_pickle=True)
    gender = as_str(d["gender"])
    fps = float(d["mocap_framerate"] if "mocap_framerate" in d else d["mocap_frame_rate"])
    idx = np.arange(0, len(d["trans"]), max(1, round(fps / FPS_OUT)))
    if max_seconds is not None:
        idx = idx[: int(max_seconds * FPS_OUT)]

    body = d["poses"][idx, :66].reshape(-1, 22, 3)  # joint 0 (body rotation) + 21 joints; fingers are skipped
    trans_z_up = d["trans"][idx]
    n = len(idx)

    # Z up (AMASS) -> Y up (demo), then rotate the whole motion so the body initially faces +Z
    to_y_up = SO3.from_x_radians(-np.pi / 2)
    roots = [to_y_up @ SO3.exp(body[t, 0]) for t in range(n)]
    forward_dir = roots[0].apply(np.array([0.0, 0.0, 1.0]))
    face_camera = SO3.from_y_radians(-np.arctan2(forward_dir[0], forward_dir[2]))
    roots = [face_camera @ r for r in roots]

    poses = np.zeros((n, 24, 3))
    poses[:, :22] = body
    poses[:, 0] = np.stack([r.log() for r in roots])

    # Height of the feet above the floor: lowest mesh point in each frame, relative to the lowest one in the whole clip
    model = models[gender]
    betas = d["betas"][:10].astype(np.float64)
    y_min = np.array([forward(model, betas, poses[t]).vertices[:, 1].min() + trans_z_up[t, 2] for t in range(n)])
    lift = np.clip(y_min - y_min.min(), 0.0, None)

    # Transition from the last pose to the first (loop without a jump): rotations interpolated on the sphere
    extra_poses, extra_lift = [], []
    for k in range(1, BLEND_FRAMES + 1):
        w = k / (BLEND_FRAMES + 1)
        frame = np.zeros((24, 3))
        for j in range(24):
            r0, r1 = SO3.exp(poses[-1, j]), SO3.exp(poses[0, j])
            frame[j] = (r0 @ SO3.exp(w * (r0.inverse() @ r1).log())).log()
        extra_poses.append(frame)
        extra_lift.append((1 - w) * lift[-1] + w * lift[0])
    return np.concatenate([poses, np.stack(extra_poses)]), np.concatenate([lift, np.array(extra_lift)])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("accad_dir", type=Path, help="the ACCAD/ACCAD folder of the extracted AMASS download")
    args = parser.parse_args()

    models = {g: SMPLModel.load(MODEL_DIR / f"smpl_{g}.npz") for g in ("female", "male")}
    OUT_DIR.mkdir(exist_ok=True)
    for number, name, stem in CLIPS:
        path = find_clip(args.accad_dir, stem)
        if path is None:
            print(f"MISSING: {args.accad_dir / stem}")
            continue
        poses, lift = convert(path, models, MAX_SECONDS.get(name))
        out = OUT_DIR / f"{number}.npz"
        np.savez(out, poses=poses, lift=lift, name=name)
        print(f"{name:20s} {len(poses) / FPS_OUT:4.1f} s | max foot height {lift.max():.2f} m -> {out.name}")


if __name__ == "__main__":
    main()
