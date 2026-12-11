# Jezikovni strežniki

Jezikovni strežnik je program, ki razume en jezik -- Python, C, Rust, Go, TypeScript in druge -- in sporoča, kaj je
narobe z besedilom, medtem ko nastaja. Ko je *Urejevalnik > Možnosti > Jezikovni strežnik* vklopljen, urejevalnik
odpre besedilo na strežniku za njegovo vrsto datoteke, mu pošilja, kar tipkate, in podčrta, kar strežnik sporoči. Če
so vklopljene *Številke vrstic*, oznaka ob številki kaže vrstico: napako, opozorilo ali opombo.

Strežnik pozna tudi imena v besedilu: kje je vsako definirano, kje se uporablja in kaj je.

| Tipka | Kaj naredi |
|---|---|
| `Alt+Down` | Pojdi na naslednjo težavo, v krogu na prvo; njeno sporočilo se prikaže mimogrede |
| `Alt+Up` | Pojdi na prejšnjo |
| `F12` | Pojdi na mesto, kjer je definirano ime pod kazalcem; če je v drugi datoteki, jo odpre -- v projektu (vtičnik *projects*) v zavihku okna projekta; več mest se ponudi v oknu |
| `Shift+F12` | Vsa mesta, kjer se uporablja ime pod kazalcem, v oknu; izberite eno, da greste nanj |
| `Ctrl+Alt+Left` | Vrni se tja, od koder je bil vzet zadnji `F12` ali sklic; znova za prejšnjega |
| `Ctrl+Shift+I` | Kaj strežnik pove o imenu pod kazalcem -- njegov tip, dokumentacija -- ob njem, do naslednje tipke |
| `Ctrl+Space` | Imena, ki lahko stojijo ob kazalcu, v oknu pod njim; tipkanje zoži seznam, `Enter` vstavi izbrano ime namesto začetega. Če je eno samo, se vstavi takoj |
| `Ctrl+Shift+Space` | Klic, v katerem je kazalec: njegovi parametri, tisti, ki se tipka, je poudarjen |
| `Ctrl+Alt+L` | Oblikuje besedilo, kot ga strežnik: zamike, presledke, prelome vrstic. Če je označen blok, samo njegove vrstice, če strežnik to zmore |
| `Shift+F6` | Preimenuje ime pod kazalcem: vpraša po novem imenu, nato ga zamenja povsod, kjer se uporablja |
| `Alt+Enter` | Kaj strežnik tu ponuja -- popravek težave pod kazalcem, ureditev uvozov -- v oknu; izberite eno, da se izvede |

Spremembe se naredijo v urejevalniku, nikoli neposredno na disku: datoteka, ki je sprememba doseže, pa ni odprta, se
odpre v lastnem oknu, besedilo je spremenjeno in ni shranjeno, da ga lahko pregledate in shranite -- ali tam
razveljavite, po en korak za vsako datoteko. Dopolnitev, ki potrebuje uvoz, prinese tudi tega, v istem koraku
razveljavitve.

Nekaj se zgodi samo od sebe med tipkanjem: po `.` se odpre okno z imeni, po `(` pa se ob kazalcu pokažejo parametri
klica in vam sledijo od enega do drugega, ko tipkate vejice -- kateri znaki to sprožijo, izbere strežnik.

Vse to je v meniju *Urejevalnik > Jezikovni strežnik* in z desnim klikom v besedilu v *Orodja jezikovnega strežnika*,
z ukazom *Težave...* (`Ctrl+Alt+P`), ki v oknu našteje vse težave in omogoča izbiro ene. Tudi če miško zadržite na
podčrtani besedi, se pokaže njeno sporočilo. `Ctrl+Shift+I` in `Ctrl+Shift+Space` dosežeta Navigator samo v
terminalu, ki govori protokol tipkovnice kitty; drugje uporabite meni.

Možnost je za nov urejevalnik izklopljena; *Jezikovni strežnik* v *Možnosti > Nastavitve > Jezikovni strežnik*
jo vklopi za vse. Kateri strežnik teče za katero datoteko, določa `lsp.ini` ob `navigator.ini`, ki ga odpre
*Možnosti > Uredi datoteko jezikovnih strežnikov*:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Vsak razdelek je [maska datotek](../panels.md#datotečne-maske); prvi, ki ustreza datoteki, izbere strežnik.
- `command` je ukazna vrstica strežnika. Prazna ali `none` pomeni, da za te datoteke ni strežnika.
- `language` je ime jezika, kot ga poznajo strežniki.
- `roots` našteje datoteke ali mape, ki označujejo vrhnjo mapo projekta, iskane od mape datoteke navzgor. Strežnik se
  zažene enkrat za vsak projekt, delijo ga vse datoteke v njem, ustavi pa se minuto po zaprtju zadnje datoteke.

Datoteka našteje običajne strežnike: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` in `jdtls`. Niso del Navigatorja: namestite tiste, ki jih želite.
Za strežnik, ki ni nameščen, se enkrat sporoči, ko ga datoteka prvič zahteva. Na strežniku se odprejo samo datoteke
na disku; datoteka na oddaljenem pogonu ali v arhivu se ureja kot prej.
