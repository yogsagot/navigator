# Navigator ræstur

Skipunin er `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` og `RIGHT` eru möppurnar sem spjöldin tvö opnast á. Með einni opnast bæði spjöldin þar; án þeirra opnast bæði
á núverandi möppu. Hvort sem er getur verið vistfang á stað annan en diskinn, til dæmis
`sftp://user@host/dir` eða `trash:///`, eða vistfang sem [viðbót](plugins.md) bætir við, til dæmis `ftp://host/`; sjá
[Staðir aðrir en diskurinn](drives.md).

Valkostur sem gefinn er á skipanalínunni gildir aðeins fyrir þá lotu. Hann sigrar
[stillingarnar](settings.md) og er aldrei skrifaður aftur í þær.

## Skrár og staðir

| Valkostur | Hvað hann gerir |
|---|---|
| `-e FILE`, `--edit FILE` | Opnar skrána í [ritlinum](editor.md) í upphafi. Gefðu hann oftar en einu sinni fyrir fleiri skrár. Nafn sem er ekki til enn er búið til þegar þú vistar |
| `--config PATH` | Les og vistar stillingarnar í annarri skrá en `~/.config/navigator/navigator.ini` |
| `--database PATH` | Geymir ferla og bókamerki í annarri skrá en `~/.local/state/navigator/navigator.db` |
| `--version` | Prentar útgáfuna og hvaða afrit af Navigator er uppsett, og hættir |

Skrárnar sem eru við hlið `navigator.ini` -- [notandavalmyndin og skráartengingar](user-menu.md), flýtilyklarnir,
litapallettur -- færast ekki með `--config`: þær eru áfram í `~/.config/navigator`.

## Litir og stafir

| Valkostur | Hvað hann gerir |
|---|---|
| `--theme NAME` | Notar aðra litasamsetningu |
| `--list-themes` | Prentar nöfn litasamsetninganna og hættir |
| `--palette dos` | Sýnir hvern lit eins og VGA-kort DOS Navigator sýndi hann, hver sem litasamsetning útstöðvarinnar er |
| `--palette terminal` | Skilur sextán litina eftir í litasamsetningu útstöðvarinnar sjálfrar |
| `--reprogram-palette` | Stillir sextán liti útstöðvarinnar á liti DOS á meðan Navigator keyrir, fyrir útstöð sem er ekki hægt að gefa liti á annan hátt |
| `--colors DEPTH` | Hversu marga liti útstöðin sýnir: `mono`, `8`, `16`, `256` eða `truecolor`. `auto` fer eftir `$COLORTERM` og `$TERM` |
| `--glyphs SET` | Hvaða stafi letur útstöðvarinnar teiknar: `ascii` teiknar ramma með `+` og `-`, `unicode` teiknar kassa, `nerd` bætir tákni við hlið hvers skráarnafns fyrir Nerd Font. `auto` giskar |
| `--marks LOOK` | Hvernig gátreitir og valhnappar líta út: `dos` er `[X]` og `(•)`, `brackets` er `[✓]` og `(●)`, `boxes` hefur enga sviga |
| `--charset NAME` | Stafasett útstöðvar sem er ekki UTF-8, til dæmis `koi8-r`, `cp866` eða `iso8859-2`. Án þess er stafasett umhverfisins notað |
| `--graphics HOW` | Hvernig skoðarinn teiknar mynd: `kitty`, `sixel`, eða `none` til að sýna bæti hennar. Án þess er útstöðin spurð |
| `--no-dim-modal` | Skilur það sem er á bak við svarglugga eftir í fullum lit, í stað daufs; `--dim-modal` kveikir aftur á því |

[Lyklar og litir](customizing.md#litir) segja meira um litasamsetningar.

## Tungumál og stefna

| Valkostur | Hvað hann gerir |
|---|---|
| `--language CODE` | Tungumál heita og skilaboða, til dæmis `lv`, `ru`, `ja` eða `en`. Án þess er *Tungumál* í stillingunum notað, annars `$LANG` |
| `--direction auto` | Speglar skjáinn þegar tungumálið er skrifað frá hægri til vinstri, eins og hebreska eða arabíska. Án valkostsins er *Textastefna* í stillingunum notuð, sem byrjar sem þetta |
| `--direction rtl` | Speglar skjáinn hvert sem tungumálið er, svo að hann lesist frá hægri til vinstri |
| `--direction ltr` | Speglar skjáinn aldrei |
| `--bidi app` | Navigator raðar texta frá hægri til vinstri sjálfur áður en hann er sendur. Án valkostsins er útstöðin þekkt og rétta leiðin valin |
| `--bidi words` | Hvert orð frá hægri til vinstri er sent öfugt, fyrir útstöð eins og kitty sem snýr því við aftur |

Sömu valkostir eru á síðunni [Viðmót](settings.md#viðmót) í stillingunum.

## Þegar eitthvað fer úrskeiðis

| Valkostur | Hvað hann gerir |
|---|---|
| `--on-error dialog` | Óvænt villa sýnir glugga með upplýsingum um hana og þú getur haldið áfram |
| `--on-error crash` | Óvænt villa lokar Navigator og prentar upplýsingar um hana |

Hvort sem er er villan bætt við `errors.log`, við hlið gagnagrunnsins: í `~/.local/state/navigator`, eða í
möppunni sem `--database` nefnir. Síðan [Kerfi](settings.md#kerfi) í stillingunum hefur sama val.

## Inni í Navigator

Að slá `nav` á skipanalínu Navigator sjálfs ræsir ekki annað eintak: hún segir að Navigator sé þegar
í gangi og að `Ctrl+O` fari aftur í hann.
