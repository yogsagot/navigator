# PDF alati

PDF alati rade na PDF datotekama odabranima na ploči: označenima ili onoj pod pokazivačem. Nalaze se u
`Alati > Dodaci > PDF alati`; *Zakreni stranice* i *Izdvoji stranice* nalaze se i u izborniku desnog klika na PDF-u
(pod *Dodaci*).

Svaka nova datoteka ide pokraj izvornika, u istu mapu, a postojeća se datoteka nikad ne prepisuje: zauzeti naziv
dobiva broj, kao u `merged (2).pdf`. Jedina je iznimka *Zakreni stranice* uz *Zamijeni izvornik*. Datoteka se
zapisuje cijela ili nikako, a dugotrajna operacija prikazuje svoj napredak i može se zaustaviti.

## Spoji

`Spoji...` stavlja stranice odabranih PDF-ova (dvaju ili više) jednu za drugom u novu datoteku. Okvir ih navodi redom
kojim će njihove stranice slijediti: pomaknite jedan s *Gore* i *Dolje* te novoj datoteci dajte naziv (isprva
`merged.pdf`).

## Rastavi na stranice

Svaka stranica svakog odabranog PDF-a postaje zasebna datoteka: od `report.pdf` nastaju `report-001.pdf`,
`report-002.pdf` i tako dalje.

## Izdvoji stranice

Pita koje stranice, a zatim ih zapisuje, redom kojim su navedene, u novu datoteku nazvanu po njima:
`report-p1-3,5.pdf`. Stranice se navode kao u dijalogu za ispis: `1-3, 5, 8-` znači stranice od 1 do 3, stranicu 5 i
od stranice 8 do kraja; `3,1` stavlja stranicu 3 ispred stranice 1.

## Zakreni stranice

Pita koje stranice (isprva sve) i u kojem smjeru: 90 stupnjeva desno, 180 stupnjeva ili 90 stupnjeva lijevo. Rezultat
ide u `report-rotated.pdf` ili, uz *Zamijeni izvornik*, preko same datoteke.

## Šifriraj i dešifriraj

`Šifriraj...` dvaput traži lozinku i zapisuje `report-encrypted.pdf`, koji pri otvaranju traži tu lozinku. Koristi
AES-256 kad je instaliran Python paket `cryptography`; bez njega koristi se slabiji RC4, o čemu ćete biti obaviješteni.

`Dešifriraj...` traži lozinku odabranih šifriranih PDF-ova i zapisuje `report-decrypted.pdf` bez nje.

PDF kojemu je potrebna lozinka ne može se spojiti, rastaviti, iz njega se ne mogu izdvojiti stranice niti ga se može
zakrenuti: najprije ga dešifrirajte.
