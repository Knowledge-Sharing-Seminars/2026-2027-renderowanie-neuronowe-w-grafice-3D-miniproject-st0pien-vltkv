# Demo SMPL w przeglądarce [ZADANIE NA ZAJĘCIACH]

W tej części labów poznacie model SMPL [1][2][3], który z kilkunastu liczb tworzy pełną siatkę 3D ludzkiego ciała. W tym celu przeklikacie się przez interaktywne demo w przeglądarce.

## Zawartość sekcji

- `vh-toolbox/`: kod demo w przeglądarce. Powstało na podstawie [vh-toolbox](https://github.com/gerardponsmoll/vh-toolbox) Gerarda Pons-Molla (Uniwersytet w Tybindze, licencja MIT) i zostało przez nas zmodyfikowane [4].
- `summary.png`: Krótkie podsumowanie sekcji.

## Przed zajęciami

Zainstalujcie demo i pobierzcie model SMPL według [README](../README.md) (**Konfiguracja Środowiska → Rejestracje i pobieranie** oraz **Python i demo w przeglądarce**).

```bash
cd 05-SMPL-Demo/vh-toolbox
source .venv/bin/activate

python scripts/prepare_smpl.py ścieżka/do/SMPL_python_v.1.1.0   # potrzebne tylko za pierwszym razem
python demos/01_smpl_viewer.py
```

Opcjonalnie możecie dodać do listy **Motion** nagrania mocap z AMASS (pobranie jest opisane w README). Uruchomcie raz `python scripts/prepare_motions.py ścieżka/do/ACCAD/ACCAD` przed startem demo. Nagrania pojawią się z dopiskiem "(ACCAD)".

## Zadanie 3 - Treść

Przeklikajcie się przez demo i odpowiedzcie na pytania.

**A. Zmiany sylwetki**
1. Suwakami `beta` zróbcie **dużą osobę** (bardzo wysoka i masywna), a po "Reset shape" **drobną osobę** (niska i bardzo szczupła). Sprawdźcie też, co zmieniają dalsze suwaki.

*Pytania:* Które dwa suwaki zmieniają ciało najmocniej? 

**B. Animacje**
1.. Odtwórzcie ruchy z panelu **Animation** (Walk, Run, Jump, Squat, Wave) na obu sylwetkach, także zmieniając kształt w trakcie. Spróbujcie modelu żeńskiego i męskiego.

*Pytania:* Co zmienia się w tym samym ruchu na różnych sylwetkach? Czy ciało przenika samo siebie i dlaczego model tego nie pilnuje?

**C. Etapy obliczeń**
1. W trakcie animacji przełączajcie **Show** od 1 do 4.

*Pytanie:* Za co odpowiada każdy z czterech etapów? Na którym postać zaczyna się ruszać i dlaczego etapy 1 do 3 zostają w T-pozie?

**D. Pose blendshapes i blend skinning**
1. Zatrzymajcie animację w przysiadzie i przełączajcie "Pose blendshapes" oraz "Blend skinning". Użyjcie kolorowania "Pose blendshape offset" i "Skinning weights: selected joint" (staw wybierzecie listą **Joint** lub klikając ciało).

*Pytanie:* Co się dzieje po wyłączeniu pose blendshapes, a co po wyłączeniu blend skinningu? Które wierzchołki zależą od kilku stawów naraz?
