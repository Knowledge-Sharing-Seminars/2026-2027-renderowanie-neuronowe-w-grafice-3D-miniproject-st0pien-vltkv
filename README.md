
<div align="center">

# Animacje Meshy, Szkielety i SMPL

### Animation · Rigging · Skinning · UniRig · SMPL

<table>
<tr>
<td align="center" width="50%">
<img src="assets/danc1.gif" width="100%" alt="Character 1 animation"/>
</td>
<td align="center" width="50%">
<img src="assets/danc2.gif" width="100%" alt="Character 2 animation"/>
</td>
</tr>
</table>

<br/>

Jakub Stępień &nbsp; ◆ &nbsp; Alicja Wojciechowska &nbsp;

---


</div>


Celem dzisiejszych zajęć jest poznanie podstawowych metod animacji obiektów i postaci trójwymiarowych. Omówimy proste techniki animacji mesha, pozwalające na bezpośrednią modyfikację parametrów modelu w czasie, a następnie przyjrzymy się animacjom szkieletowym, w których ruch obiektu jest kontrolowany za pomocą struktury kości i powiązanych z nią wierzchołków siatki. Poznamy zasady tworzenia obu rodzajów animacji w programie Blender, w tym przygotowania modeli, budowania szkieletów (rigging), definiowania klatek kluczowych oraz edycji ruchu. Opowiemy trochę o współczesnych narzędziach i technikach wykorzystywanych we współczesnej animacji, takich jak UniRig [5], Mixamo [6], motion capture oraz retargeting, które umożliwiają automatyzację procesu tworzenia i przenoszenia animacji pomiędzy różnymi modelami. Na koniec przyjrzymy się modelowi SMPL, stanowiącemu parametryczną reprezentację ludzkiego ciała, która pozwala na generowanie i animowanie realistycznych postaci 3D na podstawie parametrów opisujących kształt ciała i jego pozę [1][2].

## Struktura Repozytorium

Podzieliliśmy laby na poszczególne sekcje:

1. Introduction
2. Basic Animations
3. Skeleton Animations
4. Humanoid Animations
5. SMPL Demo
6. SMPL Homework

Znajdziecie je w odpowiednich podfolderach, w każdym z nich znajdziecie plik `Overview.md`, który oprowadzi was po każdej sekcji, sugerujemy przechodzić po sekcjach zgodnie z numeracją.

## Konfiguracja Środowiska

### 1. Blender

Na labach i w zadaniach domowych wystarczy zainstalowany Blender [7], najlepiej w wersji **5.2** lub **5.3**, ale minimum **5.0**.

Polecamy zabrać na laby myszkę ;).

### 2. Rejestracje i pobieranie

**Model SMPL** [2] (laby, sekcja **05-SMPL-Demo**)
- Zarejestruj się na https://smpl.is.tue.mpg.de, zaakceptuj licencję i potwierdź e-mail.
- Po zalogowaniu wejdź w **Downloads** i w sekcji *SMPL for Python Users* pobierz **version 1.1.0 (female/male/neutral, 300 shape PCs)**, czyli `SMPL_python_v.1.1.0.zip`.

**Dodatek SMPL-X do Blendera** [3][12] (zadanie domowe, sekcja **06-SMPL-Homework**)
- Zarejestruj się na https://smpl-x.is.tue.mpg.de (osobna rejestracja, dalej jak wyżej).
- Po zalogowaniu wejdź w **Downloads** i pobierz **SMPL-X for Blender** (`smplx_blender_addon-*.zip`). **Nie rozpakowuj pliku**, Blender instaluje dodatek bezpośrednio z ZIP-a, a model SMPL-X jest w jego środku.
- Instalacja w Blenderze jest opisana w `06-SMPL-Homework/Overview.md`, w sekcji **Instalacja dodatku**.

**Animacje AMASS** [13] (zadanie domowe, opcjonalnie także demo w przeglądarce)
- Zarejestruj się na https://amass.is.tue.mpg.de (jak wyżej) i wejdź w **Downloads**.
- Z zestawu **SMPL-X G** pobierz jeden podzbiór, **ACCAD** (plik `ACCAD.tar.bz2`), i rozpakuj go.

### 3. Python i demo w przeglądarce (sekcja 05-SMPL-Demo)

Potrzebujecie **Pythona 3.10 lub nowszego** (najlepiej z narzędziem [uv](https://docs.astral.sh/uv/)) [8].

```bash
cd 05-SMPL-Demo/vh-toolbox

uv venv --python 3.11 .venv
source .venv/bin/activate
uv pip install -e .
```

Bez `uv`: `python3 -m venv .venv`, aktywacja jak wyżej, potem `pip install -e .`.

## Quickstart

- W sekcji **03-Skeleton-Animations** zapoznaj się z treścią zadania w Overview.md, a następnie na podstawie tutorialu wykonaj je.
- W sekcji **06-SMPL-Homework** pobierz dodatek według sekcji **Rejestracje i pobieranie** powyżej, zainstaluj go w Blenderze według Overview.md i porównaj pozę z pose correctives i bez nich na dwóch sylwetkach.

## Zadania

- Zadanie w sekcji **02-Basic-Animations**: Podstawy animacji w blenderze. [Zadanie na zajęciach]
- Zadanie w sekcji **03-Skeleton-Animations**: Zadanie domowe z riggingu i i prostej animacji ręki. [Zadanie obowiązkowe]
- Zadanie w sekcji **05-SMPL-Demo**: Eksperymenty z prostym demo SMPL. [Zadanie na zajęciach]
- Zadanie w sekcji **06-SMPL-Homework**: Zadanie domowe z SMPL w blenderze, porównanie zniekształceń z i bez pose correctives. [Zadanie obowiązkowe]

## Informacje dodatkowe

Jako odskocznia od bardziej technicznej strony animacji, dla zainteresowanych bardzo polecamy zapoznanie się z 12 zasadami animacji z _The Illusion of Life: Disney Animation_ (1981) [10].

Super omówienie tych zasad z przykładami znajdziecie tu:
[https://youtu.be/uDqjIdI4bF4](https://youtu.be/uDqjIdI4bF4) [11]

> Offtop: Jest duża szansa, że kojarzycie autora tego omówienia z tej ekstra animacji:
> [https://youtu.be/B1J6Ou4q8vE](https://youtu.be/B1J6Ou4q8vE)

Generalnie te zasady były raczej tworzone z myślą o 2D i od bardziej artystycznej strony, ale warto sobie z nich zdawać sprawę.

Film autorów SMPL, który dobrze obrazuje, jak działa model (fragmenty z niego wykorzystaliśmy też w prezentacji):
[https://www.youtube.com/watch?v=kuBlUyHeV5U](https://www.youtube.com/watch?v=kuBlUyHeV5U) [14]

## Źródła:
[1] M. Loper, N. Mahmood, J. Romero, G. Pons-Moll, and M. J. Black, "SMPL: A skinned multi-person linear model," *ACM Trans. Graph.*, vol. 34, no. 6, pp. 248:1–248:16, Oct. 2015, doi: 10.1145/2816795.2818013.

[2] Max Planck Institute for Intelligent Systems, "SMPL: A skinned multi-person linear body model," 2015. [Online]. Available: https://smpl.is.tue.mpg.de. [Accessed: Dec. 1, 2026].

[3] J. Tesch, "SMPL-X Blender add-on," Max Planck Institute for Intelligent Systems, 2021. [Online]. Available: https://gitlab.tuebingen.mpg.de/jtesch/smplx_blender_addon. [Accessed: Dec. 1, 2026].

[4] G. Pons-Moll, "vh-toolbox: Interactive demos for the Virtual Humans lecture," Real Virtual Humans Lab, University of Tübingen, 2026. [Online]. Available: https://github.com/gerardponsmoll/vh-toolbox. [Accessed: Dec. 1, 2026]. (Licencja MIT; zmodyfikowane na potrzeby niniejszego kursu w sekcji `05-SMPL-Demo`.)

[5] J.-P. Zhang, C.-F. Pu, M.-H. Guo, Y.-P. Cao, and S.-M. Hu, "One model to rig them all: Diverse skeleton rigging with UniRig," *arXiv preprint arXiv:2504.12451*, Apr. 2025. [Online]. Available: https://arxiv.org/abs/2504.12451. [Accessed: Dec. 1, 2026].

[6] Adobe Inc., "Mixamo," 2026. [Online]. Available: https://www.mixamo.com. [Accessed: Dec. 1, 2026].

[7] Blender Foundation, "Blender — a 3D modelling and rendering package," 2026. [Online]. Available: https://www.blender.org. [Accessed: Dec. 1, 2026].

[8] Astral Software Inc., "uv: An extremely fast Python package and project manager," 2026. [Online]. Available: https://docs.astral.sh/uv/. [Accessed: Dec. 1, 2026].

[9] ezgif.com, "Split animated GIF into frames," 2026. [Online]. Available: https://ezgif.com/split. [Accessed: Dec. 1, 2026].

[10] F. Thomas and O. Johnston, *Disney Animation: The Illusion of Life*. New York, NY, USA: Abbeville Press, 1981.

[11] AlanBeckerTutorials, "12 Principles of Animation (Official Full Series)," YouTube, 2026. [Online]. Available: https://youtu.be/uDqjIdI4bF4. [Accessed: Dec. 1, 2026].


[12] G. Pavlakos, V. Choutas, N. Ghorbani, T. Bolkart, A. A. A. Osman, D. Tzionas, and M. J. Black, "Expressive body capture: 3D hands, face, and body from a single image," in *Proc. IEEE/CVF Conf. Computer Vision and Pattern Recognition (CVPR)*, 2019. [Online]. Available: https://smpl-x.is.tue.mpg.de. [Accessed: Dec. 1, 2026].

[13] N. Mahmood, N. Ghorbani, N. F. Troje, G. Pons-Moll, and M. J. Black, "AMASS: Archive of motion capture as surface shapes," in *Proc. IEEE/CVF Int. Conf. Computer Vision (ICCV)*, 2019. [Online]. Available: https://amass.is.tue.mpg.de. [Accessed: Dec. 1, 2026].

[14] M. J. Black, "SMPL: A skinned multi-person linear model (SIGGRAPH Asia 2015)," YouTube, 2015. [Online]. Available: https://www.youtube.com/watch?v=kuBlUyHeV5U. [Accessed: Dec. 1, 2026].
