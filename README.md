
<div align="center">

# Animacje Meshy, Szkielety i SMPL

### Animation · Rigging · Skinning · UniRig · SMPL

<table>
<tr>
<td align="center" width="50%">
<img src="PATH_TO_CHARACTER_1.gif" width="100%" alt="Character 1 animation"/>
</td>
<td align="center" width="50%">
<img src="PATH_TO_CHARACTER_2.gif" width="100%" alt="Character 2 animation"/>
</td>
</tr>
</table>

<br/>

Jakub Stępień &nbsp; ◆ &nbsp; Alicja Wojciechowska &nbsp;

---


</div>


Celem dzisiejszych zajęć jest poznanie podstawowych metod animacji obiektów i postaci trójwymiarowych. Omówimy proste techniki animacji mesha, pozwalające na bezpośrednią modyfikację parametrów modelu w czasie, a następnie przyjrzymy się animacjom szkieletowym, w których ruch obiektu jest kontrolowany za pomocą struktury kości i powiązanych z nią wierzchołków siatki. Poznamy zasady tworzenia obu rodzajów animacji w programie Blender, w tym przygotowania modeli, budowania szkieletów (rigging), definiowania klatek kluczowych oraz edycji ruchu. Opowiemy trochę o współczesnych narzędziach i technikach wykorzystywanych we współczesnej animacji, takich jak UniRig, Mixamo, motion capture oraz retargeting, które umożliwiają automatyzację procesu tworzenia i przenoszenia animacji pomiędzy różnymi modelami. Na koniec przyjrzymy się modelowi SMPL, stanowiącemu parametryczną reprezentację ludzkiego ciała, która pozwala na generowanie i animowanie realistycznych postaci 3D na podstawie parametrów opisujących kształt ciała i jego pozę.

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

### Laby

W trakcie labów wystarczy wam zainstalowany Blender najlepiej w wersji **5.2** lub **5.3**, ale minimum **5.0**.

Polecamy zabrać ze sobą myszkę ;).

Do sekcji **05-SMPL-Demo** (demo w przeglądarce) potrzebujecie dodatkowo **Pythona 3.10 lub nowszego** (najlepiej z narzędziem [uv](https://docs.astral.sh/uv/)) oraz **pobranego modelu SMPL**.

**1. Rejestracja i pobranie modelu**
- Zarejestruj się na https://smpl.is.tue.mpg.de, zaakceptuj licencję i potwierdź e-mail.
- Po zalogowaniu wejdź w **Downloads** i w sekcji *SMPL for Python Users* pobierz **version 1.1.0 (female/male/neutral, 300 shape PCs)**, czyli `SMPL_python_v.1.1.0.zip`.

**2. Instalacja demo**

```bash
cd 05-SMPL-Demo/vh-toolbox

uv venv --python 3.11 .venv
source .venv/bin/activate
uv pip install -e .
```

Bez `uv`: `python3 -m venv .venv`, aktywacja jak wyżej, potem `pip install -e .`.

### Zadania domowe

W jednym z zadań, będzie potrzebować dodatkowo tego pluginu do Blendera:

[https://gitlab.tuebingen.mpg.de/jtesch/smplx_blender_addon](https://gitlab.tuebingen.mpg.de/jtesch/smplx_blender_addon).

Dokładne instrukcję instalacji i konfiguracji będą w treści zadania.

## Quickstart

- W sekcji **03-Skeleton-Animations** zapoznaj się z treścią zadania w Overview.md, a następnie na podstawie tutorialu wykonaj je.
- W sekcji **06-SMPL-Homework** [TODO]

## Zadania

- Zadanie w sekcji **02-Basic-Animations**: Podstawy animacji w blenderze. [Zadanie na zajęciach]
- Zadanie w sekcji **03-Skeleton-Animations**: Zadanie domowe z riggingu i i prostej animacji ręki. [Zadanie obowiązkowe]
- Zadanie w sekcji **05-SMPL-Demo**: Eksperymenty z prostym demo SMPL. [Zadanie na zajęciach]
- Zadanie w sekcji **06-SMPL-Homework**: Zadanie domowe z SMPL w blenderze, porównanie zniekształceń z i bez pose correctives. [Zadanie obowiązkowe]

## Informacje dodatkowe

Jako odskocznia od bardziej technicznej strony animacji, dla zainteresowanych bardzo polecamy zapoznanie się z 12 zasadami animacji z _The Illusion of Life: Disney Animation_ (1981).

Super omówienie tych zasad z przykładami znajdziecie tu:
[https://youtu.be/uDqjIdI4bF4](https://youtu.be/uDqjIdI4bF4)

> Offtop: Jest duża szansa, że kojarzycie autora tego omówienia z tej ekstra animacji:
> [https://youtu.be/uDqjIdI4bF4](https://youtu.be/uDqjIdI4bF4)

Generalnie te zasady były raczej tworzone z myślą o 2D i od bardziej artystycznej strony, ale warto sobie z nich zdawać sprawę.

## Źródła:

> TODO
