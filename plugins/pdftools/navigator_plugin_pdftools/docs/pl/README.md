# Narzędzia PDF

Narzędzia PDF działają na plikach PDF wybranych w panelu: zaznaczonych albo tym pod kursorem. Znajdują się w
`Narzędzia > Wtyczki > Narzędzia PDF`; *Obróć strony* i *Wyodrębnij strony* są też w menu prawego przycisku myszy na
pliku PDF (pod *Wtyczki*).

Każdy nowy plik trafia obok oryginału, do tego samego katalogu, a istniejący plik nigdy nie zostaje nadpisany: zajęta
nazwa dostaje numer, jak w `merged (2).pdf`. Jedynym wyjątkiem jest *Obróć strony* z opcją *Zastąp oryginał*. Plik
jest zapisywany w całości albo wcale, a długa operacja pokazuje postęp i można ją przerwać.

## Scal

`Scal...` umieszcza strony wybranych plików PDF (dwóch lub więcej) jedna po drugiej w nowym pliku. Okno wymienia je w
kolejności, w jakiej będą następować ich strony: przesuń plik przyciskami *W górę* i *W dół* i nadaj nowemu plikowi
nazwę (na początku `merged.pdf`).

## Podziel na strony

Każda strona każdego wybranego pliku PDF staje się osobnym plikiem: z `report.pdf` powstają `report-001.pdf`,
`report-002.pdf` i tak dalej.

## Wyodrębnij strony

Pyta, które strony, a następnie zapisuje je, w podanej kolejności, do nowego pliku nazwanego od nich:
`report-p1-3,5.pdf`. Strony podaje się jak w oknie drukowania: `1-3, 5, 8-` to strony od 1 do 3, strona 5 i strony od
8 do końca; `3,1` stawia stronę 3 przed stroną 1.

## Obróć strony

Pyta, które strony (na początku wszystkie) i w którą stronę: o 90 stopni w prawo, o 180 stopni lub o 90 stopni w lewo.
Wynik trafia do `report-rotated.pdf` albo, z opcją *Zastąp oryginał*, w miejsce samego pliku.

## Zaszyfruj i odszyfruj

`Zaszyfruj...` dwukrotnie pyta o hasło i zapisuje `report-encrypted.pdf`, który przy otwieraniu prosi o to hasło.
Używa AES-256, gdy zainstalowany jest pakiet Pythona `cryptography`; bez niego używany jest słabszy RC4 i dostajesz o
tym informację.

`Odszyfruj...` pyta o hasło wybranych zaszyfrowanych plików PDF i zapisuje `report-decrypted.pdf` bez hasła.

Pliku PDF wymagającego hasła nie można scalić, podzielić, wyodrębnić z niego stron ani obrócić: najpierw go odszyfruj.
