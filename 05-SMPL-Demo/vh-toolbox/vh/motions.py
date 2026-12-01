"""Simple motions defined in code (no recordings), played back in the SMPL demo.

Each motion is a function returning (poses [T, 24, 3], foot height above the floor [T] in metres) at 30 frames per
second. Poses are axis-angle, in SMPL joint order (joint 0 = rotation of the whole body). The motions loop: the
first frame matches the last one.

SMPL rotation conventions (Y up, the body faces +Z, the left side is +X):
  * hip: a rotation about X by -angle lifts the leg forward; a rotation about Z swings the leg out to the side,
  * knee: a rotation about X by +angle bends the knee,
  * arm: the T-pose has the arm horizontal; a rotation about Z lowers or raises it,
  * spine: a rotation about X by +angle leans the torso forward, a rotation about Y twists it.

Hand-made motions are simpler than mocap recordings: they have no step asymmetry, no head micro-movements and no
weight shifting, so they look more "stylised".
"""

from __future__ import annotations

import numpy as np

from vh.rotations import axis_rotation, log_map

FPS = 30
TWO_PI = 2.0 * np.pi
PELVIS, L_HIP, R_HIP, SPINE1, L_KNEE, R_KNEE, SPINE2, L_ANKLE, R_ANKLE, SPINE3 = range(10)
NECK, HEAD = 12, 15
L_SHOULDER, R_SHOULDER, L_ELBOW, R_ELBOW = 16, 17, 18, 19


# ---------------------------------------------------------------- building blocks
def _rot(*steps: tuple[str, float]) -> np.ndarray:
    """Compose rotations about the X/Y/Z axes, applied in the given order (first step first), and return axis-angle."""
    R = np.eye(3)
    for axis, angle in steps:
        R = axis_rotation(axis, angle) @ R
    return log_map(R)


def _bump(phase: float, center: float, width: float) -> float:
    """Smooth periodic "bump" (a Gaussian on a circle) centred at `center` with width `width` [rad]."""
    d = (phase - center + np.pi) % TWO_PI - np.pi
    return float(np.exp(-0.5 * (d / width) ** 2))


def _smoothstep(x: float) -> float:
    x = min(max(x, 0.0), 1.0)
    return x * x * (3.0 - 2.0 * x)


def _leg(pose: np.ndarray, side: str, flex: float, knee: float, ankle: float = 0.0, abduct: float = 0.0) -> None:
    """flex: lifting the leg forward at the hip [rad]; knee: knee bend; abduct: moving the leg out to the side."""
    sign = 1.0 if side == "L" else -1.0
    hip, knee_joint, ankle_joint = (L_HIP, L_KNEE, L_ANKLE) if side == "L" else (R_HIP, R_KNEE, R_ANKLE)
    pose[hip] = _rot(("z", sign * abduct), ("x", -flex))
    pose[knee_joint] = (knee, 0.0, 0.0)
    pose[ankle_joint] = (ankle, 0.0, 0.0)


def _arm(pose: np.ndarray, side: str, elevation: float, forward: float = 0.0, elbow: float = 0.0) -> None:
    """elevation: arm angle from hanging down (0) through horizontal (pi/2) to straight up (pi);
    forward: swing forward; elbow: elbow bend (forearm forward)."""
    sign = 1.0 if side == "L" else -1.0
    shoulder, elbow_joint = (L_SHOULDER, L_ELBOW) if side == "L" else (R_SHOULDER, R_ELBOW)
    pose[shoulder] = _rot(("z", sign * (elevation - np.pi / 2.0)), ("x", -forward))
    pose[elbow_joint] = _rot(("y", -sign * elbow))


def _spine(pose: np.ndarray, lean: float = 0.0, twist: float = 0.0, bend: float = 0.0) -> None:
    """Forward lean (lean), twist (twist) and sideways bend (bend), split across the three spine joints."""
    for joint in (SPINE1, SPINE2, SPINE3):
        pose[joint] = _rot(("x", lean / 3.0), ("y", twist / 3.0), ("z", bend / 3.0))


def _stance(flex, knee, lean, arm_elevation, arm_forward=0.0, elbow=0.3) -> np.ndarray:
    """Symmetric pose (both legs and both arms the same), feet flat on the floor (the ankle compensates hip and knee)."""
    pose = np.zeros((24, 3))
    ankle = float(np.clip(flex - knee, -0.9, 0.9))
    for side in "LR":
        _leg(pose, side, flex, knee, ankle)
        _arm(pose, side, arm_elevation, arm_forward, elbow)
    _spine(pose, lean=lean)
    pose[NECK] = _rot(("x", -0.4 * lean))  # the head stays roughly upright
    pose[HEAD] = _rot(("x", -0.4 * lean))
    return pose


def _interpolate(keys: list[tuple[int, np.ndarray]], n_frames: int) -> np.ndarray:
    """Smooth transition (smoothstep) between key poses (frame number, pose)."""
    poses = np.zeros((n_frames, 24, 3))
    for (f0, p0), (f1, p1) in zip(keys[:-1], keys[1:]):
        for f in range(f0, min(f1, n_frames - 1) + 1):
            w = _smoothstep((f - f0) / max(1, f1 - f0))
            poses[f] = (1.0 - w) * p0 + w * p1
    return poses


# ---------------------------------------------------------------- motions
def walk(n_frames: int = 36) -> tuple[np.ndarray, np.ndarray]:
    """Walking in place: legs and arms swing in opposite phase, the knee bends in the swing phase, pelvis and shoulders twist."""
    poses = np.zeros((n_frames, 24, 3))
    for f in range(n_frames):
        p = TWO_PI * f / n_frames
        for side, phase in (("L", p), ("R", p + np.pi)):
            flex = 0.12 + 0.38 * np.cos(phase)
            knee = 0.06 + 0.12 * _bump(phase, 0.25 * np.pi, 0.5) + 0.95 * _bump(phase, 1.35 * np.pi, 0.5)
            _leg(poses[f], side, flex, knee, ankle=float(np.clip(0.5 * (flex - knee), -0.5, 0.5)))
            swing = -0.35 * np.cos(phase)  # the arm swings forward when the leg on the same side is behind
            _arm(poses[f], side, 0.12, swing, 0.3 + 0.3 * max(0.0, swing / 0.35))
        yaw, twist = -0.12 * np.cos(p), 0.16 * np.cos(p)
        poses[f, PELVIS] = _rot(("y", yaw), ("z", 0.04 * np.sin(2.0 * p)))
        _spine(poses[f], lean=0.06, twist=twist)
        poses[f, HEAD] = _rot(("y", -(yaw + twist)))  # the head looks straight ahead
    return poses, np.zeros(n_frames)


def run(n_frames: int = 24) -> tuple[np.ndarray, np.ndarray]:
    """Running in place: bigger swing, more bent elbows and knees, leaning torso, flight phases."""
    poses = np.zeros((n_frames, 24, 3))
    lift = np.zeros(n_frames)
    for f in range(n_frames):
        p = TWO_PI * f / n_frames
        for side, phase in (("L", p), ("R", p + np.pi)):
            flex = 0.30 + 0.65 * np.cos(phase)
            knee = 0.25 + 0.15 * _bump(phase, 0.2 * np.pi, 0.6) + 1.45 * _bump(phase, 1.3 * np.pi, 0.55)
            _leg(poses[f], side, flex, knee, ankle=float(np.clip(0.4 * (flex - knee), -0.6, 0.6)))
            swing = -0.65 * np.cos(phase)
            _arm(poses[f], side, 0.18, swing, 1.45 - 0.2 * np.cos(phase))
        yaw, twist = -0.18 * np.cos(p), 0.25 * np.cos(p)
        poses[f, PELVIS] = _rot(("y", yaw), ("z", 0.05 * np.sin(2.0 * p)))
        _spine(poses[f], lean=0.28, twist=twist)
        poses[f, NECK] = _rot(("x", -0.1))
        poses[f, HEAD] = _rot(("x", -0.12), ("y", -(yaw + twist)))
        lift[f] = 0.09 * max(0.0, np.sin(2.0 * p - 0.3))  # two flight phases per cycle
    return poses, lift


def jump(n_frames: int = 60) -> tuple[np.ndarray, np.ndarray]:
    """Jump straight up: arm swing and crouch, take-off, flight with bent legs, landing with cushioning."""
    rest = _stance(0.05, 0.08, 0.03, 0.15, 0.0, 0.25)
    crouch = _stance(1.00, 1.70, 0.50, 0.25, -0.9, 0.20)    # crouch, arms behind the body
    takeoff = _stance(0.10, 0.15, 0.12, 2.80, 0.2, 0.10)    # extension, arms up
    tuck = _stance(0.70, 1.20, 0.20, 2.70, 0.1, 0.15)       # flight, legs tucked
    landing = _stance(0.55, 0.80, 0.35, 0.25, 1.0, 0.30)    # landing, arms forward
    absorb = _stance(1.00, 1.70, 0.50, 0.25, 1.0, 0.30)     # cushioning
    recover = _stance(0.30, 0.50, 0.15, 0.20, 0.2, 0.25)
    keys = [(0, rest), (8, crouch), (14, takeoff), (24, tuck), (34, landing), (40, absorb), (52, recover), (n_frames - 1, rest)]
    poses = _interpolate(keys, n_frames)
    lift = np.zeros(n_frames)
    for f in range(14, 35):  # flight parabola: take-off at frame 14, landing at frame 34
        t = (f - 14) / 20.0
        lift[f] = 4.0 * 0.55 * t * (1.0 - t)
    return poses, lift


def squat(n_frames: int = 60) -> tuple[np.ndarray, np.ndarray]:
    """Squat with the arms stretched forward."""
    rest = _stance(0.05, 0.08, 0.03, 0.15, 0.0, 0.25)
    down = _stance(1.30, 2.10, 0.45, 0.30, 1.45, 0.10)
    keys = [(0, rest), (24, down), (32, down), (n_frames - 1, rest)]
    return _interpolate(keys, n_frames), np.zeros(n_frames)


def wave(n_frames: int = 72) -> tuple[np.ndarray, np.ndarray]:
    """Waving with the right hand as a greeting."""
    poses = np.stack([_stance(0.05, 0.08, 0.03, 0.15, 0.0, 0.25)] * n_frames)
    for f in range(n_frames):
        a = _smoothstep(f / 12.0) * (1.0 - _smoothstep((f - 58) / 12.0))  # raising, waving, lowering
        _arm(poses[f], "R", 0.15 + a * 2.35, 0.25 * a, 0.25 + a * (0.55 + 0.45 * np.sin(TWO_PI * (f - 12) / 10.0)))
        _spine(poses[f], lean=0.03, bend=0.05 * a)
        poses[f, HEAD] = _rot(("z", -0.1 * a))
    return poses, np.zeros(n_frames)


MOTIONS = {"Chód": walk, "Bieg": run, "Skok": jump, "Przysiad": squat, "Machanie ręką": wave}
