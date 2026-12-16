# Volūdys serveri

Volūdys serveris ir programa, kura saprūt vīnu volūdu -- Python, C, Rust, Go, TypeScript i cytys -- i pasoka, kas nav
kuorteibā ar tekstu, kamār jū roksta. Kod ir īslēgts *Redaktors > Īstatejumi > Volūdys serveris*, redaktors attaisa
tekstu serverī sovam faila tipam, syuta jam, kū rakstat, i pasvītroj, kū serveris pasoka. Kod ir īslēgti *Rindu numeri*,
zeime pi numera ruoda rindu: kļyuda, breidynuojums voi pīzeime.

Serveris zyna ari vuordus tekstā: kur kotrs ir defināts, kur tys lītuots i kas tys ir.

| Tausteņs | Kū tys dora |
|---|---|
| `Alt+Down` | Puorīt iz nuokamū problemu, riņķī iz pyrmū; juos ziņuojums īsi paruodās |
| `Alt+Up` | Puorīt iz tū, kurs bejs pyrma |
| `F12` | Puorīt iz vītu, kur ir defināts vuords zam kursora, attaisūt juo failu, ka tys ir cyts -- projektā (spraudnis *projects*) projekta lūga šķierklī; vairokys vītys pīduovoj lūgā |
| `Shift+F12` | Vysys vītys, kur lītuots vuords zam kursora, lūgā; izaleseit vīnu, kab puorītu iz jū |
| `Ctrl+Alt+Left` | Atpakaļ iz vītu, nu kurys paņemts pādejais `F12` voi atsauce; vēļreiz iz tū, kurs bejs pyrma |
| `Ctrl+Shift+I` | Kū serveris soka par vuordu zam kursora -- juo tips, dokumentacejis -- pi juo, cikom nuokamais tausteņs |
| `Ctrl+Space` | Vuordi, kuri var byut pi kursora, lūgā zam juo; rakstūt saroksts sašaurynojas, `Enter` īlīk izalasātū vīnu sāktā vuorda vītā. Vīns vuords īt īškā uzreiz |
| `Ctrl+Shift+Space` | Izaicynuojums, kurā ir kursors: juo parametri, tys, kuru roksta, izdalāts |
| `Ctrl+Alt+L` | Nūformatēt tekstu tai, kai dora serveris: īvylkumi, tukšumi, rindu puornasumi. Ka ir atzeimuots bloks, viņ juo rindys, ka serveris var |
| `Shift+F6` | Puorsaukt vuordu zam kursora: vaicoj jaunū vuordu, tod izmaina jū vysur, kur tys lītuots |
| `Alt+Enter` | Kū serveris pīduovoj dareit itymā vītā -- izlobuot problemu zam kursora, sakuortuot īvazuma -- lūgā; izaleseit vīnu, kab jū izpyldeitu |

Tys, kū itī izmaina, izmainejās redaktorā, nikod tīši diskā: fails, kuru izmaina sasnādz i kurs nav attaiseits, teik
attaiseits sovā lūgā, ar izmainātū tekstu, bet nasaglobuots, tai ka varat jū apskateit i saglobuot -- voi atsaukt tī,
pa vīnam solim kotram failam. Pabeigšona, kurai vajag īvazuma, atnas ari jū, tymā pat atsaukšonys solī.

Daļa nūteik pate, kamār rakstat: pa `.` attaiseidzās vuordu lūgs, a pa `(` izaicynuojuma parametri paruodās pi kursora i
sekoj jums nu vīna da ūtra, kamār rakstat komatus -- kuras rokstzeimes itū dora, izalasa serveris.

Vysi jī ir *Redaktors > Volūdys serveris* i, ar lobū klikšķi tekstā, *Volūdys servera reiki*, kopā ar *Problemys...*
(`Ctrl+Alt+P`), kura lūgā uzskaita vysys problemys, nu kurom izavielēt vīnu. Pelis uzturēšona iz pasvītrota vuorda ari
paruoda juo ziņuojumu. `Ctrl+Shift+I` i `Ctrl+Shift+Space` sasnādz Navigator viņ terminalī, kurs runoj kitty tastaturys
protokolu; cytur lītojit izvieļni.

Īstatejums ir izslēgts jaunam redaktoram; *Volūdys serveris* *Īstatejumi > Īstatejumi > Volūdys serveris* īslēdz jū
vysim. Kurs serveris dorbojās kuram failam, nūsauc `lsp.ini` pi `navigator.ini`, kuru attaisa *Īstatejumi >
Volūdys serveru fails*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Kotra sadaļa ir [faila maska](../panels.md#failu-maskys); pyrmuo, kura atbylst failam, izavielej serveri.
- `command` ir servera komandrinda. Tukša voi `none` nūzeimoj, ka itim failim servera nav.
- `language` ir volūdys vuords, kai jū zyna serveri.
- `roots` nūsauc failus voi direktorejis, kuri nūzeimoj projekta augšejū direktoreju, meklejūt nu faila direktorejis iz augšu. Serveris teik
  paleists vīnu reizi kotram projektam i kūpeigi lītuots vysim juo failim, i apstoj minūti piec tuo, kod aiztaiseits
  pādejais juo fails.

Failā ir uzskaiti izplatītī serveri: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` i `jdtls`. Jī nav Navigator daļa: instalejit tūs, kurus gribit.
Par nainstalātu pasoka vīnu reizi, kod fails pyrmū reizi jū pīprosa. Serverī attaisa viņ diskā esūšus failus; fails
attuoluos diskā voi arhivā teik lobuots kai agruok.
