# Sprogservere

En sprogserver er et program, der forstår ét sprog -- Python, C, Rust, Go, TypeScript og andre -- og fortæller, hvad
der er galt med en tekst, mens den skrives. Med *Editor > Indstillinger > Sprogserver* slået til åbner editoren teksten
på serveren for dens filtype, sender den, hvad du skriver, og understreger det, serveren rapporterer. Med *Linjenumre*
slået til viser et mærke ved siden af nummeret linjen: en fejl, en advarsel eller en note.

Serveren kender også navnene i teksten: hvor hvert er defineret, hvor det bruges, og hvad det er.

| Tast | Hvad den gør |
|---|---|
| `Alt+Down` | Gå til det næste problem, rundt til det første; dets meddelelse vises i forbifarten |
| `Alt+Up` | Gå til det forrige |
| `F12` | Gå til, hvor navnet ved markøren er defineret, og åbn dets fil, hvis det er en anden -- i et projekt (udvidelsen *projects*), i en fane i projektets vindue; flere steder tilbydes i en boks |
| `Shift+F12` | Hvert sted, navnet ved markøren bruges, i en boks; vælg ét for at gå til det |
| `Ctrl+Alt+Left` | Gå tilbage til, hvor den sidste `F12` eller henvisning blev taget fra; igen for den før |
| `Ctrl+Shift+I` | Hvad serveren siger om navnet ved markøren -- dets type, dets dokumentation -- ved siden af det, indtil næste tast |
| `Ctrl+Space` | De navne, der kan stå ved markøren, i en boks under den; når du skriver, indsnævres listen, `Enter` sætter det valgte i stedet for det begyndte navn. Er der kun ét, indsættes det med det samme |
| `Ctrl+Shift+Space` | Kaldet, markøren står i: dets parametre, den der skrives nu markeret |
| `Ctrl+Alt+L` | Opstil teksten, som serveren gør: indrykninger, mellemrum, linjeskift. Med en blok markeret kun dens linjer, hvis serveren kan |
| `Shift+F6` | Omdøb navnet ved markøren: den spørger efter det nye navn og ændrer det derefter overalt, hvor det bruges |
| `Alt+Enter` | Hvad serveren tilbyder at gøre her -- rette problemet under markøren, rydde op i importerne -- i en boks; vælg ét for at gøre det |

Det, disse ændrer, ændres i editoren, aldrig direkte på disken: en fil, ændringen når, og som ikke er åben, åbnes i
et vindue for sig med teksten ændret og ikke gemt, så du kan se på den og gemme den -- eller fortryde det der, ét trin
for hver fil. En fuldførelse, der kræver en import, bringer også den, i samme fortrydelsestrin.

Noget kommer af sig selv, mens du skriver: efter et `.` åbner boksen med navne, og efter en `(` vises kaldets
parametre ved siden af markøren og følger dig fra den ene til den næste, mens du skriver kommaerne -- hvilke tegn der
gør dette, er serverens valg.

Alle findes under *Editor > Sprogserver* og, med et højreklik i teksten, under *Værktøjer til sprogserver*, med
*Problemer...* (`Ctrl+Alt+P`), som opregner hvert problem i en boks, hvor man kan vælge ét. Hvis musen hviler på et
understreget ord, vises også dets meddelelse. `Ctrl+Shift+I` og `Ctrl+Shift+Space` når kun Navigator i en terminal, der
taler kittys tastaturprotokol; andre steder bruges menuen.

Valget er slået fra for en ny editor; *Sprogserver* i *Valg > Indstillinger > Sprogserver* slår det til for alle.
Hvilken server der kører for hvilken fil, står i `lsp.ini` ved siden af `navigator.ini`, som *Valg > Redigér
sprogserverfil* åbner:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Hver sektion er en [filmaske](../panels.md#filmasker); den første, der passer til filen, vælger serveren.
- `command` er serverens kommandolinje. Tom, eller `none`, betyder ingen server til de filer.
- `language` er sprogets navn, som servere kender det.
- `roots` angiver de filer eller mapper, der markerer et projekts øverste mappe, og der søges fra filens mappe og opad.
  En server startes én gang for hvert projekt og deles af hver fil i det, og stoppes et minut efter, at dens sidste
  fil er lukket.

Filen opregner de sædvanlige servere: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` og `jdtls`. De er ikke en del af Navigator: installér dem, du vil have.
En, der ikke er installeret, meldes én gang, når en fil første gang beder om den. Kun filer på disken åbnes på en
server; en fil på et fjerndrev eller i et arkiv redigeres som før.
