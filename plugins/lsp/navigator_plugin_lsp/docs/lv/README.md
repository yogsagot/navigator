# Valodu serveri

Valodas serveris ir programma, kas saprot vienu valodu -- Python, C, Rust, Go, TypeScript un citas -- un pasaka, kas
tekstā ir nepareizi, kamēr to raksta. Kad *Editor > Options > Language server* ir ieslēgts, redaktors atver tekstu
serverī, kas paredzēts tā faila veidam, sūta tam to, ko rakstāt, un pasvītro to, ko serveris ziņo. Kad ieslēgti arī
*Line numbers*, atzīme blakus numuram parāda, kas rindā ir: kļūda, brīdinājums vai piezīme.

Serveris zina arī tekstā esošos nosaukumus: kur katrs ir definēts, kur tas lietots un kas tas ir.

| Taustiņš | Ko tas dara |
|---|---|
| `Alt+Down` | Pāriet uz nākamo problēmu, no beigām atkal uz pirmo; tās ziņojums uz brīdi parādās |
| `Alt+Up` | Pāriet uz iepriekšējo |
| `F12` | Pāriet uz vietu, kur definēts nosaukums pie kursora, atverot tā failu, ja tas ir cits -- projektā (spraudnis *projects*) projekta loga cilnē; vairākas vietas piedāvā lodziņā |
| `Shift+F12` | Katra vieta, kur lietots nosaukums pie kursora, lodziņā; izvēlieties vienu, lai pārietu uz to |
| `Ctrl+Alt+Left` | Atpakaļ uz vietu, no kuras pēdējo reizi pārgāja ar `F12` vai uz atsauci; vēlreiz -- uz iepriekšējo |
| `Ctrl+Shift+I` | Ko serveris saka par nosaukumu pie kursora -- tā tips, dokumentācija -- blakus tam, līdz nākamajam taustiņam |
| `Ctrl+Space` | Nosaukumi, kas var stāvēt pie kursora, lodziņā zem tā; rakstīšana sašaurina sarakstu, `Enter` ieliek izvēlēto iesāktā nosaukuma vietā. Vienīgo ieliek uzreiz |
| `Ctrl+Shift+Space` | Izsaukums, kurā atrodas kursors: tā parametri, rakstāmais izcelts |
| `Ctrl+Alt+L` | Izkārto tekstu tā, kā to dara serveris: atkāpes, tukšumi, rindu pārnesumi. Ja iezīmēts bloks, tikai tā rindas, ja serveris to prot |
| `Shift+F6` | Pārdēvē nosaukumu pie kursora: pajautā jauno nosaukumu un tad nomaina to visur, kur tas lietots |
| `Alt+Enter` | Ko serveris piedāvā šeit izdarīt -- novērst problēmu zem kursora, sakārtot importus -- lodziņā; izvēlieties vienu, lai to izdarītu |

Tas, ko tie maina, tiek mainīts redaktorā, nekad uzreiz diskā: fails, kuru izmaiņa skar, bet kas nav atvērts, tiek
atvērts savā logā, teksts izmainīts un atstāts nesaglabāts, lai to varētu apskatīt un saglabāt -- vai tur atsaukt,
pa vienam solim katram failam. Papildinājums, kam vajadzīgs imports, atnes arī to, tajā pašā atsaukšanas solī.

Daļa no tā notiek pati, kamēr rakstāt: pēc `.` atveras nosaukumu lodziņš, bet pēc `(` izsaukuma parametri parādās
blakus kursoram un, rakstot komatus, seko no viena uz nākamo -- kuras rakstzīmes to dara, izvēlas serveris.

Tie visi ir *Editor > Language server* un, tekstā noklikšķinot ar labo pogu, *Language server tools*, kopā ar *Problems...* (`Ctrl+Alt+P`), kas parāda visas problēmas lodziņā, lai
izvēlētos vienu. Arī peles turēšana virs pasvītrota vārda parāda tā ziņojumu. `Ctrl+Shift+I` un `Ctrl+Shift+Space`
Navigator sasniedz tikai terminālī, kas runā kitty tastatūras protokolu; citur izmantojiet izvēlni.

Jaunam redaktoram šī opcija ir izslēgta; *Valodas serveris* sadaļā *Iestatījumi > Uzstādījumi > Valodas serveris* to ieslēdz
visiem. Kurš serveris darbojas kuram failam, nosaka `lsp.ini` blakus `navigator.ini`, ko atver *Options > Language
servers file edit*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Katra sadaļa ir [failu maska](../panels.md#failu-maskas); serveri izvēlas pirmā sadaļa, kas atbilst failam.
- `command` ir servera komandrinda. Tukša vai `none` nozīmē, ka šiem failiem servera nav.
- `language` ir valodas nosaukums tā, kā to zina serveri.
- `roots` nosauc failus vai mapes, kas iezīmē projekta augšējo mapi; tos meklē, sākot no faila mapes uz augšu.
  Serveri palaiž vienreiz katram projektam, un to kopīgi izmanto visi projekta faili; to aptur minūti pēc tam, kad
  aizvērts tā pēdējais fails.

Failā uzskaitīti parastie serveri: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` un `jdtls`. Tie nav Navigator daļa: instalējiet tos, kurus vēlaties.
Par neinstalētu serveri pasaka vienreiz, kad kāds fails to pirmo reizi pieprasa. Serverī atver tikai failus diskā;
failu attālā diskā vai arhīvā rediģē tāpat kā līdz šim.
