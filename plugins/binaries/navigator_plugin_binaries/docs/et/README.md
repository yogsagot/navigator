# Binaarfailid

Plugin binaries näitab, mis on käivitatav fail või teek. `F3` sellisel failil avab selle puuna, samamoodi nagu `F3`
näitab JSON-faili andmeid: avage haru klahviga `Enter` või `Right`, otsige klahviga `F7`, kopeerige väärtus klahvidega
`Ctrl+Shift+C`. `Shift+F3` lülitub faili baitidele ja `Alt+F3` näitab baite kohe algusest.

Faili tuntakse ära selle esimeste baitide, mitte nime järgi, nii et avaneb ka laiendita programm:

| Liik | Kust see pärineb |
|---|---|
| ELF | Linux, BSD-d ja enamik teisi Unixi süsteeme: programmid, `.so`-teegid, `.o`-objektid, tuuma moodulid |
| PE | Windows ja EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS ja iOS, sealhulgas universaalfailid, mis sisaldavad mitut arhitektuuri |

## Mida puu sisaldab

- **Fail**: tee, suurus ja liik.
- **Päis**: 32 või 64 bitti, baitide järjestus, protsessor, tüüp (programm, teek, objekt), sisenemispunkt. ELF-i puhul
  programmi interpretaator (dünaamiline linkur).
- **Programmi päised**, **Sektsioonid** (ELF, PE), **Laadimiskäsud** ja **Segmendid** (Mach-O): kus iga osa failis ja
  mälus asub.
- **Dünaamiline** (ELF): teegid, mida see vajab, selle enda soname ja käivitusteed.
- **Vajalikud teegid**: iga teek, mille see laadib, ja kust see selles arvutis leitaks, või *ei leitud*. ELF-i puhul on
  see see, mida teeks dünaamiline linkur: käivitusteed, `LD_LIBRARY_PATH`, `/etc/ld.so.cache` ja vaikekataloogid, ning
  arvesse läheb ainult sama protsessori ja suurusega teek. **Kõik laaditud teegid** järgib ka teekide endi vajadusi,
  nagu teeb `ldd`, midagi käivitamata. Windowsi faili puhul otsitakse ainult selle enda kataloogist.
- **Sümbolid**, **Dünaamilised sümbolid** (ELF, Mach-O), **Impordid** ja **Ekspordid** (PE): iga nimi, selle liik ja
  aadress, või *määramata*, kui seda pakub mõni teine teek.
- **Stringid**: failis olevad loetava teksti jadad, nagu `strings` need leiab, igaüks oma nihke all.
- **Probleemid**: mida ei õnnestunud lugeda, kui fail on rikutud või poolik. See, mida õnnestus lugeda, kuvatakse
  ikkagi.

Suurt faili loetakse kasti *Faili lugemine* all, mille `Esc` katkestab. Nii loetakse ainult kettal olevaid faile; teisel
seadmel näitab `F3` baite.

Paneeli kontekstimenüüs (paremklõps) on osas *Pluginad* käivitataval failil või teegil kirje *Binaarfaili teave*, mis
avab puu ka siis, kui `F3` on seatud baite näitama.

## Seaded

`Valikud > Seaded > Binaarfailid`:

| Seade | Mida see teeb |
|---|---|
| *F3 avab käivitatava faili teabe* | Väljas olles näitab `F3` binaarfaili baite nagu iga teise faili puhul; kontekstimenüü (osas *Pluginad*) avab puu ikkagi |
| *Lühim string* | Vähim järjestikuste märkide arv, mida loetakse stringiks (alguses 6) |
| *Stringe kõige rohkem* | Suurim stringide arv, mida puu hoiab (alguses 50000); 0 ei loetle ühtki ja loeb kiiremini |
