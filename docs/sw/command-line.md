# Kuanzisha Navigator

Amri ni `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` na `RIGHT` ni folda ambazo paneli mbili hufunguka juu yake. Ukitoa moja, paneli zote mbili hufunguka hapo; bila yoyote,
zote hufunguka kwenye folda ya sasa. Yoyote inaweza kuwa anwani ya mahali pengine zaidi ya diski, kama `sftp://user@host/dir` au `trash:///`, au ile ambayo [programu-jalizi](plugins.md) huongeza, kama `ftp://host/`;
tazama
[Mahali pengine zaidi ya diski](drives.md).

Chaguo linalotolewa kwenye mstari wa amri hutumika kwa kikao hicho tu. Hushinda
[mipangilio](settings.md) na halihifadhiwi kamwe kwenye mipangilio hiyo.

## Faili na mahali

| Chaguo | Kinachofanya |
|---|---|
| `-e FILE`, `--edit FILE` | Hufungua faili katika [kihariri](editor.md) mwanzoni. Litoe mara nyingi kwa faili zaidi. Jina lisilokuwepo bado hutengenezwa unapohifadhi |
| `--config PATH` | Husoma na kuhifadhi mipangilio katika faili nyingine badala ya `~/.config/navigator/navigator.ini` |
| `--database PATH` | Huweka historia na alamisho katika faili nyingine badala ya `~/.local/state/navigator/navigator.db` |
| `--version` | Huchapisha toleo na nakala ipi ya Navigator imesakinishwa, kisha hutoka |

Faili zilizo kando ya `navigator.ini` -- [menyu ya mtumiaji na uhusishaji wa faili](user-menu.md), njia za mkato za
vitufe, paleti -- hazihami pamoja na `--config`: hubaki katika `~/.config/navigator`.

## Rangi na herufi

| Chaguo | Kinachofanya |
|---|---|
| `--theme NAME` | Hutumia mpangilio mwingine wa rangi |
| `--list-themes` | Huchapisha majina ya mipangilio ya rangi, kisha hutoka |
| `--palette dos` | Huonyesha kila rangi kama kadi ya VGA ya DOS Navigator ilivyoionyesha, bila kujali mpangilio wa rangi wa terminal yenyewe |
| `--palette terminal` | Huacha rangi kumi na sita kwa mpangilio wa rangi wa terminal yenyewe |
| `--reprogram-palette` | Huweka rangi kumi na sita za terminal kuwa za DOS wakati Navigator inaendeshwa, kwa terminal isiyoweza kupewa rangi kwa njia nyingine |
| `--colors DEPTH` | Terminal inaonyesha rangi ngapi: `mono`, `8`, `16`, `256` au `truecolor`. `auto` hufuata `$COLORTERM` na `$TERM` |
| `--glyphs SET` | Herufi zipi fonti ya terminal huchora: `ascii` huchora fremu kwa `+` na `-`, `unicode` huchora visanduku, `nerd` huongeza ikoni kando ya kila jina la faili kwa Nerd Font. `auto` hukisia |
| `--marks LOOK` | Jinsi visanduku vya kuteua na vitufe vya redio vinavyoonekana: `dos` ni `[X]` na `(•)`, `brackets` ni `[✓]` na `(●)`, `boxes` haina mabano |
| `--charset NAME` | Seti ya herufi ya terminal isiyo UTF-8, kama `koi8-r`, `cp866` au `iso8859-2`. Bila hiyo ile ya locale hutumika |
| `--graphics HOW` | Jinsi kitazamaji huchora picha: `kitty`, `sixel`, au `none` kuonyesha baiti zake. Bila hiyo terminal huulizwa |
| `--no-dim-modal` | Huacha kilicho nyuma ya kisanduku cha mazungumzo kwa rangi kamili, badala ya hafifu; `--dim-modal` hukirudisha |

[Vitufe na rangi](customizing.md#rangi) vina maelezo zaidi kuhusu mandhari.

## Lugha na mwelekeo

| Chaguo | Kinachofanya |
|---|---|
| `--language CODE` | Lugha ya maelezo mafupi na ujumbe, kama `lv`, `ru`, `ja` au `en`. Bila hiyo *Lugha* ya mipangilio hutumika, vinginevyo `$LANG` |
| `--direction auto` | Huakisi skrini lugha inapoandikwa kutoka kulia kwenda kushoto, kama Kiebrania au Kiarabu. Bila chaguo hili *Mwelekeo* wa mipangilio hutumika, ambao huanza kuwa huu |
| `--direction rtl` | Huakisi skrini bila kujali lugha, ili isomwe kutoka kulia kwenda kushoto |
| `--direction ltr` | Haiakisi skrini kamwe |
| `--bidi app` | Navigator yenyewe hupanga maandishi ya kulia-kwenda-kushoto kabla ya kuyatuma. Bila chaguo hili terminal hutambuliwa na njia sahihi huchaguliwa |
| `--bidi words` | Kila neno la kulia-kwenda-kushoto hutumwa likiwa limegeuzwa, kwa terminal kama kitty inayolirudisha tena |

Chaguo hizo hizo zipo kwenye ukurasa wa [Kiolesura](settings.md#kiolesura) wa mipangilio.

## Kitu kikienda vibaya

| Chaguo | Kinachofanya |
|---|---|
| `--on-error dialog` | Hitilafu isiyotarajiwa huonyesha kisanduku chenye maelezo yake, nawe waweza kuendelea |
| `--on-error crash` | Hitilafu isiyotarajiwa hutoka kwenye Navigator na kuchapisha maelezo yake |

Kwa njia yoyote hitilafu huongezwa kwenye `errors.log`, kando ya hifadhidata: katika `~/.local/state/navigator`, au katika
folda ambayo `--database` inataja. Ukurasa wa [Mfumo](settings.md#mfumo) wa mipangilio una chaguo hilo hilo.

## Ndani ya Navigator

Kuandika `nav` kwenye mstari wa amri wa Navigator yenyewe hakuanzishi nakala ya pili: husema kuwa Navigator tayari
inaendeshwa na kwamba `Ctrl+O` hurudi kwake.
