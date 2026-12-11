# Keeleserverid

Keeleserver on programm, mis mõistab ühte keelt -- Python, C, Rust, Go, TypeScript ja teised -- ning ütleb, mis
tekstil kirjutamise ajal viga on. Kui *Redaktor > Valikud > Keeleserver* on sees, avab redaktor teksti selle failitüübi
serveris, saadab sellele, mida trükite, ja allajoonib selle, millest server teatab. Kui *Reanumbrid* on sees, näitab
numbri kõrval märk rida: viga, hoiatus või märkus.

Server teab ka tekstis olevaid nimesid: kus iga on defineeritud, kus seda kasutatakse ja mis see on.

| Klahv | Mida teeb |
|---|---|
| `Alt+Down` | Läheb järgmise probleemi juurde, ringiga esimese juurde; selle teade näidatakse möödaminnes |
| `Alt+Up` | Läheb eelmise juurde |
| `F12` | Läheb kohta, kus kursori all olev nimi on defineeritud, avades selle faili, kui see on teine -- projektis (lisamoodul *projects*) projekti akna kaardil; mitu kohta pakutakse kastis |
| `Shift+F12` | Kõik kohad, kus kursori all olevat nime kasutatakse, kastis; valige üks, et sinna minna |
| `Ctrl+Alt+Left` | Läheb tagasi sinna, kust viimane `F12` või viide võeti; uuesti eelmise juurde |
| `Ctrl+Shift+I` | Mida server kursori all olevast nimest ütleb -- selle tüüp, dokumentatsioon -- selle kõrval, kuni järgmise klahvini |
| `Ctrl+Space` | Nimed, mis kursorile võivad minna, kastis selle all; trükkimine kitsendab loendit, `Enter` paneb valitud nime alustatud nime asemele. Ainus nimi läheb sisse kohe |
| `Ctrl+Shift+Space` | Kutse, milles kursor on: selle parameetrid, trükitav neist esile tõstetud |
| `Ctrl+Alt+L` | Vormindab teksti nii nagu server: taanded, tühikud, reamurdmised. Kui plokk on märgitud, ainult selle read, kui server oskab |
| `Shift+F6` | Nimetab kursori all oleva nime ümber: küsib uue nime ja muudab selle kõikjal, kus seda kasutatakse |
| `Alt+Enter` | Mida server siin teha pakub -- parandada kursori all olev probleem, korrastada impordid -- kastis; valige üks, et see teha |

Mida need muudavad, muudetakse redaktoris, mitte kunagi otse kettal: fail, kuhu muudatus ulatub ja mis pole avatud,
avatakse omaenda aknas, tekst muudetud ja salvestamata, nii et saate seda vaadata ja salvestada -- või seal tagasi
võtta, üks samm iga faili kohta. Lõpetamine, mis vajab importi, toob selle kaasa samas tagasivõtmise sammus.

Mõni neist tuleb trükkimisel iseenesest: pärast `.` avaneb nimede kast ja pärast `(` näitavad kutse parameetrid
kursori kõrval ning järgivad teid ühelt järgmisele, kui trükite komasid -- millised märgid seda teevad, on serveri
valik.

Kõik need on menüüs *Redaktor > Keeleserver* ja teksti peal parema klõpsuga menüüs *Keeleserveri tööriistad*,
koos käsuga *Probleemid...* (`Ctrl+Alt+P`), mis loetleb kõik probleemid kastis, kust üks valida. Hiire hoidmine
allajoonitud sõnal näitab ka selle teadet. `Ctrl+Shift+I` ja
`Ctrl+Shift+Space` jõuavad Navigatorini ainult terminalis, mis oskab kitty klaviatuuriprotokolli; mujal kasutage
menüüd.

Valik on uue redaktori jaoks väljas; *Keeleserver* menüüs *Valikud > Seaded > Keeleserver* lülitab
selle sisse kõigile. See, milline server millise faili jaoks töötab, on `lsp.ini`, mis asub faili `navigator.ini`
kõrval ja mille avab *Valikud > Muuda keeleserverite faili*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Iga sektsioon on [failimask](../panels.md#failimaskid); esimene, mis failile sobib, valib serveri.
- `command` on serveri käsurida. Tühi või `none` tähendab, et nende failide jaoks serverit pole.
- `language` on keele nimi, nagu serverid seda tunnevad.
- `roots` nimetab failid või kaustad, mis märgivad projekti ülemist kausta, otsituna faili kaustast ülespoole.
  Server käivitatakse iga projekti jaoks üks kord, seda jagavad kõik selle failid ja see peatatakse minut pärast
  selle viimase faili sulgemist.

Fail loetleb tavalised serverid: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` ja `jdtls`. Need pole Navigatori osa: paigaldage need, mida
soovite. Paigaldamata serverist öeldakse üks kord, kui fail seda esimest korda küsib. Serveris avatakse ainult
kettal olevad failid; kaugseadmel või arhiivis olevat faili muudetakse nagu varem.
