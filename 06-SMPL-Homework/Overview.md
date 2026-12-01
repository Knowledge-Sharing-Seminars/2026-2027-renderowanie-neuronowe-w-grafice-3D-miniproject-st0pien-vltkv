# SMPL w Blenderze: pose correctives [ZADANIE DOMOWE]

W tej części porównacie, jak wygląda ciało SMPL-X [3] w pozie z pose correctives i bez nich, na dwóch różnych sylwetkach. Do zadania potrzebujecie dodatku do Blendera [7], który tworzy z modelu SMPL-X [3] zrigowaną postać.

## Zawartość sekcji

- `Overview.md`: treść zadania i instalacja dodatku w Blenderze.
- `summary.png`: Krótkie podsumowanie sekcji.

## Instalacja dodatku

Najpierw pobierzcie ZIP dodatku **SMPL-X for Blender** według [README](../README.md) (**Konfiguracja Środowiska → Rejestracje i pobieranie**). Nie rozpakowujcie go. 

1. W Blenderze: **Edit → Preferences → Get Extensions → Install from Disk** i wskażcie pobrany ZIP.
2. W **Preferences → Add-ons** sprawdźcie, że `SMPL-X for Blender` jest włączony.
3. W widoku 3D wciśnijcie **N** (panel boczny). Wszystkie funkcje dodatku są w zakładce **SMPL Models**.

## Zadanie 4 - Treść

1. W panelu **SMPL Models** wybierzcie model **SMPL-X locked head** i kliknijcie **Add Animation**. Wskażcie plik `.npz` z pobranego zestawu ACCAD (np. z folderu `Male2Running_c3d`). W oknie opcji ustawcie orientację **AMASS** i włączcie **Use keyframed corrective pose weights** (domyślnie wyłączone, a bez tego pose correctives nie zmieniają się w trakcie animacji). Dodatek utworzy animowaną postać.
2. Wczytajcie ten sam plik drugi raz i przesuńcie nową postać na bok (**G**, **X**). Obie postacie wykonują wtedy dokładnie ten sam ruch.
3. Ustawcie postaciom różne sylwetki: zaznaczcie postać, wpiszcie wzrost i wagę i kliknijcie **Measurements to Shape**. Wzrost i wagę dobierzcie dowolnie, byle postacie wyraźnie się różniły (np. 150 cm i 45 kg oraz 190 cm i 110 kg). Przy każdej postaci kliknijcie potem **Update Joint Locations**.
4. Odtwórzcie animację (spacja) i poszukajcie klatki, w której różnica między wersją z pose correctives i bez nich jest najlepiej widoczna. Ta sama klatka musi być użyta dla obu postaci. Jeśli różnic nie widać, zaznaczcie postać i kliknijcie **Update Pose Shapes**.
5. Zróbcie zrzuty ekranu (lub renderujcie) tej klatki dla obu postaci, każdej **z** włączonymi i **bez** pose correctives (przycisk włączający i wyłączający pose correctives w panelu SMPL Models). Użyjcie tego samego ujęcia kamery. Ustawcie kamerę tak, żeby było widać miejsca, w których wersje się różnią.
6. Odpowiedzcie krótko na pytania poniżej.
7. Jako rozwiązanie wrzućcie **4 obrazy** (2 sylwetki × z/bez pose correctives) i odpowiedzi.

*Pytania:*
1. W których miejscach ciała wersje z pose correctives i bez nich się różnią? Jak wygląda siatka w tych miejscach bez correctives?
2. Czy różnica wygląda tak samo na obu sylwetkach? Czy jest bardziej widoczna na szczuplejszej, czy na masywniejszej postaci?
