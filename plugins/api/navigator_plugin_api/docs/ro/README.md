# Client API

![O cerere în clientul API: metoda și URL-ul, mediul, paginile cererii și JSON-ul primit înapoi](shots/api-request.svg)

Clientul API trimite cereri HTTP și arată ce vine înapoi, cum fac Postman și Bruno. Păstrează cererile așa cum o face
Bruno: o **colecție** este un director care conține un fișier `bruno.json`, iar fiecare cerere este un fișier text
`.bru` din el, astfel încât o colecție poate fi răsfoită într-un panou, păstrată în git și deschisă și în Bruno.

`Enter` pe un fișier `.bru` deschide cererea în fereastra ei. *Utilitare > Pluginuri > Client API* are restul:

| Intrare | Ce face |
|---|---|
| *Cerere nouă...* | O cerere în directorul panoului, numită într-o casetă. Un director care nu face parte din nicio colecție devine una |
| *Import cURL...* | O comandă `curl`, lipită, deschisă ca cerere nouă |
| *Import Postman...* | O colecție Postman (v2.1) transformată în colecție într-un director nou din directorul panoului |
| *Import OpenAPI...* | Un document OpenAPI 3 (JSON sau YAML) transformat în colecție: o cerere pentru fiecare operație, un director pentru fiecare etichetă, un mediu pentru fiecare server |
| *Medii...* | Mediile colecției în care se află panoul |
| *Istoric...* | Ce a fost trimis, cele mai noi întâi |

## Fereastra cererii

Linia de sus conține metoda, URL-ul și *Trimitere*; linia de sub ea, **mediul** din care sunt completate
`{{variables}}` ale cererii. Sub ele sunt paginile cererii:

- *Parametri*: interogarea. Urmează URL-ul, iar URL-ul o urmează pe ea.
- *Antete*: antetele proprii ale cererii. Cele ale directoarelor ei și ale colecției (`folder.bru`,
  `collection.bru`) sunt adăugate la trimitere, cele ale cererii având întâietate.
- *Corp*: tipul său -- niciunul, JSON, text, XML, un formular codificat URL sau un formular multipart -- și textul său,
  în editor, sau câmpurile sale. Un câmp multipart a cărui valoare este `@file(path)` trimite acel fișier.
- *Autentificare*: niciuna, *inherit* (cea a directorului sau a colecției), Basic, Bearer, o cheie API într-un antet
  sau în interogare, ori credențiale de client OAuth2, al căror token este obținut o dată și păstrat până expiră.
- *Variabile*: variabilele proprii ale cererii.

Pe o pagină cu linii, `Ins` adaugă una, `Enter` o editează, `Del` o șterge, iar `Space` o comută între trimisă și
păstrată dar netrimisă, la fel ca butoanele de lângă listă.

Sub pagini este ce a venit înapoi: starea, timpul scurs și mărimea, apoi corpul -- JSON indentat și colorat, Markdown
și HTML afișate cum le afișează `F3` -- și antetele. O variabilă pe care nu o setează nimic este numită lângă mediu
și trimisă așa cum este scrisă.

| Tastă | Ce face |
|---|---|
| `Ctrl+Enter` | Trimite cererea. *Cerere > Oprire* o oprește |
| `F2` | Salvează cererea în fișierul ei `.bru`. O cerere nesalvată niciodată cere un nume |
| `F3` | Corpul răspunsului într-o fereastră de vizualizare |
| `Shift+F3` | Un corp JSON ca arborele de date al lui `F3` |
| `Shift+F2` | Salvează corpul răspunsului într-un fișier |

*Cerere > Copiere ca cURL* pune cererea în clipboard ca o comandă `curl`, cu variabilele completate și autentificarea
adăugată. Salvarea păstrează ce fereastra nu arată: o colecție făcută în Bruno își păstrează scripturile și testele,
pe care clientul API nu le rulează.

## Variabile și medii

`{{name}}` în URL, într-un antet, într-un câmp sau în corp este completat la trimiterea cererii, din primul dintre
acestea care îl setează: variabilele proprii ale cererii, cele ale directoarelor ei (cel mai apropiat întâi), mediul
ales, apoi cele proprii ale colecției. `{{process.env.NAME}}` citește fișierul `.env` de lângă `bruno.json`, apoi
mediul propriu al lui Navigator.

*Medii...* listează mediile colecției (`environments/NAME.bru`) și variabilele fiecăruia. O variabilă marcată
*Secret* își păstrează valoarea în portcheiul desktopului, niciodată în fișier: fișierul doar o numește, astfel încât
o colecție poate fi partajată fără parolele și tokenurile ei. Fără portchei, puneți valoarea unui secret în fișierul
`.env`, sub același nume.

## Istoric

Fiecare cerere trimisă este păstrată împreună cu ce a primit înapoi. *Istoric...* le listează; filtrul păstrează
liniile care conțin ce se tastează în el. `Enter` deschide o cerere așa cum a fost trimisă, nesalvată, cu răspunsul
afișat; `F3` arată răspunsul; `Del` șterge intrarea. *Golire istoric*, pe pagina *Pornire* din *Opțiuni > Setări*, îl golește la fiecare pornire, așa cum golește și istoricele lui Navigator.

## În panouri

Coloana *Metodă*, bifată în *Configurare coloane*, arată metoda fiecărei cereri lângă numele ei. Un clic dreapta pe un
fișier `.bru` oferă *Deschidere în client API* și *Copiere ca cURL*, cererea așa cum este scrisă.

## Setări

*Opțiuni > Setări > Client API* are timpul limită, dacă redirecționările sunt urmate și certificatele verificate, cel
mai mare corp de răspuns citit, câte cereri păstrează istoricul și dacă `Enter` pe un fișier `.bru` îl deschide aici.
Pluginul are nevoie de `httpx`; fără el nu se trimite nimic, iar fereastra cererii spune ce trebuie instalat.
