---
title: Zin "Głośne Jeżyce" (grudzień 2026)
type: index
domain: jezyce
obszar: zin
updated: 2026-12-10
---

# Zin "Głośne Jeżyce" (grudzień 2026)

Ośmiostronicowy zin A5 mieszkańców o Jeżycach i Poznaniu. Stan faktów na 10.12.2026. Egzemplarz bezpłatny, do czytania, drukowania i rozdawania. Każda liczba w zinie ma przypis w nawiasie, który prowadzi do [pełnej listy źródeł](zrodla.md).

## Pobierz

| Plik | Do czego | Format | Rozmiar |
|---|---|---|---|
| [zin-jezyce-czytanie.pdf](zin-jezyce-czytanie.pdf) | czytanie na ekranie, wysyłka mailem | 8 stron A5 po kolei | ok. 2,4 MB |
| [zin-jezyce-druk-A4.pdf](zin-jezyce-druk-A4.pdf) | druk w domu albo w punkcie ksero, złożenie w zeszyt A5 | 4 strony A4 w poziomie (impozycja) | ok. 2,4 MB |

Druk: dwustronnie, skala 100%, obrót po krótkiej krawędzi, dwie kartki A4 złożone na pół i włożone jedna w drugą. Szczegóły i próba na jednej kartce: [instrukcja druku](INSTRUKCJA-DRUKU.md).

## Co jest w środku

1. Okładka.
2. Po co ten zin. Za co kochamy i co się udało.
3. Ludzie, którzy działają dla Jeżyc: skład Rady Osiedla Jeżyce i radni Rady Miasta z okręgu I (według BIP), organizacje i sąsiedzi. Co się dzieje na Jeżycach: wydarzenia od grudnia 2026 do lutego 2027.
4. Dąbrowskiego: za głośno w dzień i w nocy (pomiar ZDM z 05.2026 na odcinku Żeromskiego-Polna: 70,1 dB w dzień przy normie 68 dB, 63,9 dB w nocy przy normie 60 dB). Obiecane. A jak jest? Tabela obietnic i stanu na 10.12.2026.
5. Jak tu przejść, przejechać, odpocząć: tunel do Sołacza i przejście pod linią 351, chodnik i łącznik Dąbrowskiego 87-Barańczaka, Rynek Jeżycki.
6. Rada Osiedla: zadań dużo, pieniędzy mało. Miasto nazywa osiedla jednostkami reprezentującymi potrzeby mieszkańców. Rada Osiedla Jeżyce ma średnio ok. 676 tys. zł rocznie (ok. 33 zł na mieszkańca) i nie ma osobowości prawnej, a radni pracują społecznie, po godzinach. Głosuj na radnych z dzielnicy: frekwencja w okręgu I i w wyborach do Rady Osiedla.
7. Bez projektów, bez partnerstwa: chronologia inwestycji dewelopera na Dąbrowskiego i dzierżawy łącznika Barańczaka-Dąbrowskiego w relacji z Radą Osiedla.
8. Zapytaj Prezydenta: 12 pytań do wycięcia (torowisko, hałas, koordynator, przejście pod linią 351, projekty deweloperów, pieniądze dla osiedli). Co jeszcze możesz zrobić. Źródła w skrócie, zdjęcia, fonty, licencja.

## Pliki

- [`zrodla.md`](zrodla.md): pełna lista źródeł z adresami i datą dostępu, pogrupowana tematycznie, z numerami stron zinu.
- [`INSTRUKCJA-DRUKU.md`](INSTRUKCJA-DRUKU.md): układ arkuszy, druk dwustronny, składanie.
- [`ZDJECIA-LICENCJE.md`](ZDJECIA-LICENCJE.md): autor, licencja, link i zmiany redakcji dla każdego z 6 zdjęć.
- `sklad/`: źródło składu, z którego powstały oba PDF-y.
    - [`sklad/zin.html`](sklad/zin.html) i [`sklad/zin.css`](sklad/zin.css): 8 stron A5 w HTML i CSS.
    - [`sklad/zin-druk-A4.html`](sklad/zin-druk-A4.html): impozycja na A4, generowana z `zin.html` skryptem [`sklad/build_druk.py`](sklad/build_druk.py). Kolejność arkuszy: [8|1], [2|7], [6|3], [4|5].
    - `sklad/img/`: 6 zdjęć po obróbce (kadr, zmniejszenie, zamazanie tablic i numeru telefonu, bez metadanych).
    - `sklad/fonts/`: Archivo Black i Source Serif 4 (instancje statyczne, rozmiar optyczny 12), SIL Open Font License 1.1, teksty licencji w `OFL.txt` w katalogach fontów, pochodzenie plików w [`ZRODLA-FONTOW.txt`](sklad/fonts/ZRODLA-FONTOW.txt).

## Jak przebudować PDF-y

PDF-y powstały w Chrome headless (HeadlessChrome 158). Po zmianie `zin.html` albo `zin.css`:

```bash
cd jezyce/zin/sklad
python3 -I build_druk.py .
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
OPT=(--headless=new --disable-gpu --no-first-run --no-pdf-header-footer
     --virtual-time-budget=8000 --user-data-dir="$(mktemp -d)")
"$CHROME" "${OPT[@]}" --print-to-pdf=../zin-jezyce-czytanie.pdf "file://$PWD/zin.html"
"$CHROME" "${OPT[@]}" --print-to-pdf=../zin-jezyce-druk-A4.pdf "file://$PWD/zin-druk-A4.html"
```

Kontrola po przebudowie: `pdfinfo` (8 stron A5 i 4 strony A4), `pdffonts` (tylko podzbiory Archivo Black i Source Serif 4 jako CID TrueType), podgląd stron przez `pdftoppm`. Skrypt w `zin.html` zapisuje w atrybucie `data-fit` elementu `body` wolne miejsce na każdej stronie w mm (wartość ujemna oznacza przepełnienie).

## Do uzupełnienia przed drukiem nakładu

- s. 2: adres e-mail redakcji.
- s. 8: link i kod QR do pełnej listy źródeł. Adres tej listy na stronie repo: https://swistaczek.github.io/poznan/jezyce/zin/zrodla/
- s. 8: pola "Druk" i "Nakład".
- `zrodla.md`: dokładny adres pliku uchwały [MPZP A1 2024] w BIP.
- s. 3: terminy wydarzeń sprawdzić tuż przed drukiem, bo mogą się zmienić.

## Licencja

Tekst i układ zinu: CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.pl). Zdjęcia zachowują licencje autorów (CC0 1.0 albo CC BY-SA 4.0), szczegóły w [`ZDJECIA-LICENCJE.md`](ZDJECIA-LICENCJE.md). Fonty: SIL Open Font License 1.1.

## Dane osobowe

Odpowiedzi instytucji na pisma mieszkańców ("pismo do mieszkańca") są cytowane tylko sygnaturą i datą, bez danych wnioskodawcy. Na zdjęciach zamazane są tablice rejestracyjne i numer telefonu z banera. Kontakty w zinie to wyłącznie publiczne skrzynki i linie instytucji. Z imienia i nazwiska wymieniamy osoby pełniące funkcje publiczne (radni i członkowie Zarządu Osiedla Jeżyce, radni Rady Miasta, według BIP), autorów zdjęć i publikacji oraz postacie historyczne.

## Powiązane sprawy w repo

- [Hałas na ul. Dąbrowskiego](../../dabrowskiego/halas/index.md)
- [Przejście Jeżyce-Sołacz pod linią 351](../rowery/index.md)
- [Komunikacja piesza, przejście przy Dąbrowskiego 87](../komunikacja/index.md)
- [Zieleń, skwer przy ul. św. Wawrzyńca](../zielen/index.md)
- [Jeżyce, strona główna inicjatywy](../index.md)
