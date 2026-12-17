# Asistent

Pluginul assistant îi cere lui Claude, modelul AI al Anthropic, să explice fișiere, să scrie o comandă de shell pentru
ce descrieți și să scrie mesaje de commit. Trimite ceva doar când alegeți una dintre comenzile lui și spune ce trimite
înaintea primei cereri dintr-o sesiune.

Aveți nevoie de o cheie API Anthropic, din Claude Console (`console.anthropic.com`). Setați-o în
`Opțiuni > Setări > Asistent` cu *Cheie API...*, sau în variabila de mediu `ANTHROPIC_API_KEY`. Dacă unealta în linie
de comandă a Anthropic este autentificată (`ant auth login`), aceasta este folosită când nu este setată nicio cheie.
Cererile sunt facturate contului căruia îi aparține cheia.

## Comenzi

| Comandă | Unde | Ce face |
|---|---|---|
| *Explicarea acestui fișier* | `Utilitare > Pluginuri > Asistent`, meniul de clic dreapta al unui fișier (sub *Pluginuri*) | Trimite fișierul de sub cursor și deschide explicația lui Claude în vizualizator: ce este fișierul, cum este alcătuit, ce iese în evidență |
| *Rezumatul acestui fișier* | La fel | Esența fișierului în câteva propoziții și punctele lui principale |
| *Comandă din descriere...* | `Utilitare > Pluginuri > Asistent` | Întreabă ce trebuie să facă comanda și pune comanda scrisă de Claude în linia de comandă, cu o notă care spune ce face. **Nu este rulată**: citiți-o, modificați-o dacă este nevoie și apăsați chiar dumneavoastră `Enter` |
| *Sugerare mesaj (Asistent)...* | Fereastra Commit a pluginului git, meniul `Git` | Trimite ce este pregătit (`git diff --cached`) și pune mesajul scris de Claude în linia mesajului. Editați-l înainte de commit |

Răspunsurile de la *Explicarea* și *Rezumatul* sunt pagini Markdown, păstrate în directorul cache al lui Navigator,
astfel încât le puteți deschide din nou din `Istoric vizualizare fișiere`.

## Ce se trimite

- *Explicarea* și *Rezumatul*: numele fișierului și textul lui. Pentru un fișier mai mare decât limita din setări
  (inițial 256 KiB) se pune o întrebare: puteți trimite prima lui parte sau nimic. Fișierele binare nu se trimit.
- *Comandă din descriere*: ce ați tastat, calea directorului panoului activ, numele shell-ului și al sistemului de
  operare. Niciun nume de fișier și niciun conținut de fișier.
- *Sugerare mesaj*: modificările pregătite, până la aceeași limită.

Prima cerere din fiecare sesiune Navigator întreabă înainte de trimitere, numind ce se trimite și modelul. Nu se
trimite nimic când pornește Navigator, când este listat un director sau când vizualizați un fișier.

Când modelul refuză să răspundă, sunteți anunțat. Cu Opus și Sonnet, cererea poartă mecanismul de rezervă de pe
serverul Anthropic: dacă un model refuză din motive de siguranță, răspunde în locul lui un altul ales de Anthropic, în
cadrul aceleiași cereri.

## Setări

`Opțiuni > Setări > Asistent`:

| Setare | Ce face |
|---|---|
| *Model* | Claude Opus 5.5 (cel mai capabil, inițial), Sonnet 5.5 (mai rapid, la jumătate de preț) sau Haiku 5.5 (cel mai rapid și cel mai ieftin) |
| *Efort* | Cât se gândește modelul înainte să răspundă. Inițial *Mediu*; *Ridicat* este mai lent și costă mai mult, *Redus* este mai rapid |
| *Maxim trimis din fișier* | Limita, în KiB, peste care se pune o întrebare despre un fișier |
| *Întrebare înaintea primei cereri din sesiune* | Dezactivat, nu se întreabă nimic decât dacă un fișier este prea mare |
| *Cheie API...* | Setează cheia, păstrată în portcheiul desktopului când este bifat *Salvare în portchei*, altfel în `navigator.ini` ca text simplu. O cheie goală o elimină. Linia de alături spune de unde vine cheia folosită |
