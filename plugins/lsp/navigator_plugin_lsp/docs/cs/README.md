# Jazykové servery

Jazykový server je program, který rozumí jednomu jazyku -- Pythonu, C, Rustu, Go, TypeScriptu a dalším -- a říká,
co je v textu špatně, zatímco se píše. Se zapnutou volbou *Editor > Nastavení > Jazykový server* editor otevře text
na serveru pro jeho druh souboru, posílá mu, co píšete, a podtrhává, co server hlásí. Se zapnutou volbou *Čísla
řádků* ukazuje značka vedle čísla stav řádku: chybu, varování nebo poznámku.

Server zná také jména v textu: kde je každé definováno, kde je použito a co je zač.

| Klávesa | Co dělá |
|---|---|
| `Alt+Down` | Přejde na další problém, za posledním na první; jeho zpráva se mimochodem zobrazí |
| `Alt+Up` | Přejde na předchozí |
| `F12` | Přejde tam, kde je definováno jméno pod kurzorem, a otevře jeho soubor, je-li jiný -- v projektu (zásuvný modul *projects*) v kartě okna projektu; více míst nabídne v dialogovém okně |
| `Shift+F12` | Všechna místa, kde je jméno pod kurzorem použito, v dialogovém okně; vyberte jedno a přejdete na ně |
| `Ctrl+Alt+Left` | Vrátí se tam, odkud byl proveden poslední `F12` nebo odkaz; znovu pro ten předchozí |
| `Ctrl+Shift+I` | Co server říká o jméně pod kurzorem -- jeho typ, jeho dokumentaci -- vedle něj, až do další klávesy |
| `Ctrl+Space` | Jména, která mohou stát na místě kurzoru, v dialogovém okně pod ním; psaní seznam zužuje, `Enter` vloží vybrané místo započatého jména. Jediné se vloží hned |
| `Ctrl+Shift+Space` | Volání, ve kterém je kurzor: jeho parametry, právě psaný zvýrazněný |
| `Ctrl+Alt+L` | Rozvrhne text tak, jak to dělá server: odsazení, mezery, zalomení řádků. S označeným blokem jen jeho řádky, pokud to server umí |
| `Shift+F6` | Přejmenuje jméno pod kurzorem: zeptá se na nové jméno a pak je změní všude, kde je použito |
| `Alt+Enter` | Co server nabízí zde udělat -- opravit problém pod kurzorem, uklidit importy -- v dialogovém okně; vyberte jednu možnost a provede se |

Co tyto příkazy mění, se mění v editoru, nikdy přímo na disku: soubor, kterého se změna týká a který není otevřený,
se otevře ve vlastním okně, s textem změněným a neuloženým, takže si jej můžete prohlédnout a uložit -- nebo změnu
tam vrátit, jeden krok pro každý soubor. Doplnění, které potřebuje import, jej přinese také, v tomtéž kroku zpět.

Něco z toho přichází samo během psaní: po `.` se otevře dialogové okno se jmény a po `(` se vedle kurzoru zobrazí
parametry volání, které vás při psaní čárek provázejí od jednoho k dalšímu -- které znaky to dělají, je volbou
serveru.

Všechny jsou v nabídce *Editor > Jazykový server* a po kliknutí pravým tlačítkem do textu v nabídce *Nástroje
jazykového serveru*, spolu s položkou *Problémy* (`Ctrl+Alt+P`), která vypíše všechny problémy v dialogovém okně,
ze kterého jeden vyberete. Zprávu ukáže také podržení myši nad podtrženým slovem. `Ctrl+Shift+I`
a `Ctrl+Shift+Space` se k Navigatoru dostanou jen v terminálu, který umí protokol klávesnice kitty; jinde použijte
nabídku.

Pro nový editor je volba vypnutá; *Jazykový server* ve *Volby > Nastavení > Jazykový server* ji zapne pro
všechny. Který server běží pro který soubor, určuje `lsp.ini` vedle `navigator.ini`, který otevře *Volby > Soubor
jazykových serverů*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Každý oddíl je [maska souborů](../panels.md#masky-souborů); server vybere první, která souboru odpovídá.
- `command` je příkazový řádek serveru. Prázdný, nebo `none`, znamená pro tyto soubory žádný server.
- `language` je jméno jazyka tak, jak jej znají servery.
- `roots` uvádí soubory nebo složky, které označují nejvyšší složku projektu; hledají se od složky souboru nahoru.
  Server se spustí jednou pro každý projekt, sdílejí jej všechny soubory v něm a zastaví se minutu po zavření
  posledního z nich.

Soubor uvádí obvyklé servery: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` a `jdtls`. Nejsou součástí Navigatoru: nainstalujte ty, které chcete.
Server, který není nainstalován, je ohlášen jednou, když si jej soubor poprvé vyžádá. Na serveru se otevírají jen
soubory na disku; soubor na vzdálené jednotce nebo v archivu se upravuje jako dřív.
