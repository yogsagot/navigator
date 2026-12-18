# Operații PDF

Operațiile PDF lucrează cu fișierele PDF selectate în panou: cele marcate sau cel de sub cursor. Se află în
`Utilitare > Pluginuri > Operații PDF`; *Rotire pagini* și *Extragere pagini* se găsesc și în meniul de clic dreapta al
unui PDF (sub *Pluginuri*).

Fiecare fișier nou este pus lângă original, în același director, iar un fișier existent nu este niciodată suprascris:
un nume deja ocupat primește un număr, ca în `merged (2).pdf`. Singura excepție este *Rotire pagini* cu
*Înlocuire fișier original*. Un fișier este scris întreg sau deloc, iar o operație lungă își arată progresul și poate
fi oprită.

## Îmbinare

`Îmbinare...` pune paginile PDF-urilor selectate (două sau mai multe) unele după altele într-un fișier nou. Caseta le
enumeră în ordinea în care le vor urma paginile: mutați unul cu *Mutare în sus* și *Mutare în jos* și dați un nume
fișierului nou (la început `merged.pdf`).

## Împărțire în pagini

Fiecare pagină a fiecărui PDF selectat devine un fișier separat: `report.pdf` dă `report-001.pdf`, `report-002.pdf` și
așa mai departe.

## Extragere pagini

Întreabă care pagini, apoi le scrie, în ordinea în care au fost scrise, într-un fișier nou numit după ele:
`report-p1-3,5.pdf`. Paginile se scriu ca într-o casetă de dialog de tipărire: `1-3, 5, 8-` înseamnă paginile de la 1
la 3, pagina 5 și de la pagina 8 până la sfârșit; `3,1` pune pagina 3 înaintea paginii 1.

## Rotire pagini

Întreabă care pagini (la început toate) și în ce sens: 90 de grade în sens orar, 180 de grade sau 90 de grade în sens
antiorar. Rezultatul ajunge în `report-rotated.pdf` sau, cu *Înlocuire fișier original*, peste fișierul însuși.

## Criptare și decriptare

`Criptare...` cere o parolă de două ori și scrie `report-encrypted.pdf`, care cere acea parolă la deschidere. Folosește
AES-256 când pachetul Python `cryptography` este instalat; fără el, se folosește RC4, mai slab, și vi se spune acest
lucru.

`Decriptare...` cere parola PDF-urilor criptate selectate și scrie `report-decrypted.pdf` fără parolă.

Un PDF care cere parolă nu poate fi îmbinat, împărțit sau rotit și nici nu se pot extrage pagini din el: decriptați-l
mai întâi.
