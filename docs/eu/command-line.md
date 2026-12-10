# Navigator abiaraztea

Komandoa `nav` da:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` eta `RIGHT` bi panelak irekitzen diren karpetak dira. Batekin, bi panelak hantxe irekitzen dira; bat ere gabe, biak uneko karpetan irekitzen dira. Bietako edozein disko ez den beste leku baten helbidea izan daiteke, adibidez `sftp://user@host/dir` edo `trash:///`, edo [osagarri](plugins.md) batek gehitzen duen bat, adibidez `ftp://host/`; ikus [Diskoa ez diren lekuak](drives.md).

Komando-lerroan emandako aukera batek saio horretan soilik balio du. [Ezarpenen](settings.md) aldean nagusitzen da eta ez da inoiz haietan berridazten.

## Fitxategiak eta lekuak

| Aukera | Zer egiten duen |
|---|---|
| `-e FILE`, `--edit FILE` | Fitxategia [editorean](editor.md) irekitzen du hasieran. Eman behin baino gehiagotan fitxategi gehiagorako. Oraindik existitzen ez den izen bat gordetzean sortzen da |
| `--config PATH` | Ezarpenak `~/.config/navigator/navigator.ini` ez den beste fitxategi batean irakurri eta gordetzen ditu |
| `--database PATH` | Historiak eta laster-markak `~/.local/state/navigator/navigator.db` ez den beste fitxategi batean gordetzen ditu |
| `--version` | Bertsioa eta Navigator-en zein kopia instalatuta dagoen inprimatzen ditu, eta irten egiten da |

`navigator.ini` fitxategiaren ondoan dauden fitxategiak -- [erabiltzaile-menua eta fitxategi-elkarteak](user-menu.md), laster-teklak, paletak -- ez dira `--config` aukerarekin mugitzen: `~/.config/navigator` karpetan geratzen dira.

## Koloreak eta karaktereak

| Aukera | Zer egiten duen |
|---|---|
| `--theme NAME` | Beste kolore-eskema bat erabiltzen du |
| `--list-themes` | Kolore-eskemen izenak inprimatzen ditu, eta irten egiten da |
| `--palette dos` | Kolore bakoitza DOS Navigator-en VGA txartelak erakusten zuen bezala erakusten du, terminalaren kolore-eskema propioa zein den kontuan hartu gabe |
| `--palette terminal` | Hamasei koloreak terminalaren kolore-eskema propioaren esku uzten ditu |
| `--reprogram-palette` | Terminalaren hamasei koloreak DOS-enetara ezartzen ditu Navigator exekutatzen den bitartean, kolorerik beste inolako moduz eman ezin dakiokeen terminal batentzat |
| `--colors DEPTH` | Terminalak zenbat kolore erakusten dituen: `mono`, `8`, `16`, `256` edo `truecolor`. `auto` aukerak `$COLORTERM` eta `$TERM` jarraitzen ditu |
| `--glyphs SET` | Terminalaren letra-tipoak zer karaktere marrazten dituen: `ascii` aukerak markoak `+` eta `-` karaktereekin marrazten ditu, `unicode` aukerak kutxak marrazten ditu, `nerd` aukerak ikono bat gehitzen du fitxategi-izen bakoitzaren ondoan Nerd Font letra-tipo baterako. `auto` aukerak asmatu egiten du |
| `--marks LOOK` | Kontrol-laukiek eta aukera-botoiek nolako itxura duten: `dos` aukera `[X]` eta `(•)` da, `brackets` aukera `[✓]` eta `(●)`, `boxes` aukerak ez du parentesirik |
| `--charset NAME` | UTF-8 ez den terminal baten karaktere-multzoa, adibidez `koi8-r`, `cp866` edo `iso8859-2`. Hori gabe lokalaren multzoa erabiltzen da |
| `--graphics HOW` | Ikustaileak irudi bat nola marrazten duen: `kitty`, `sixel`, edo `none` bere byteak erakusteko. Hori gabe terminalari galdetzen zaio |
| `--no-dim-modal` | Elkarrizketa-koadro baten atzean dagoena kolore osoan uzten du, ilun jarri beharrean; `--dim-modal` aukerak berriro aktibatzen du |

[Teklak eta koloreak](customizing.md#koloreak) orriak gaiei buruz gehiago dio.

## Hizkuntza eta norabidea

| Aukera | Zer egiten duen |
|---|---|
| `--language CODE` | Etiketen eta mezuen hizkuntza, adibidez `lv`, `ru`, `ja` edo `en`. Hori gabe ezarpenetako *Hizkuntza* erabiltzen da, eta, bestela, `$LANG` |
| `--direction auto` | Pantaila ispilatzen du hizkuntza eskuinetik ezkerrera idazten denean, adibidez hebreera edo arabiera. Aukera hori gabe ezarpenetako *Norabidea* erabiltzen da, hura honekin hasten baita |
| `--direction rtl` | Pantaila ispilatzen du hizkuntza edozein dela ere, eskuinetik ezkerrera irakur dadin |
| `--direction ltr` | Ez du inoiz pantaila ispilatzen |
| `--bidi app` | Navigator-ek berak antolatzen du eskuinetik ezkerrerako testua bidali aurretik. Aukera hori gabe terminala ezagutzen da eta bide egokia aukeratzen da |
| `--bidi words` | Eskuinetik ezkerrerako hitz bakoitza buelta emanda bidaltzen da, kitty bezalako terminal batentzat, hark berriro itzultzen duelako |

Aukera berak ezarpenen [Interfazea](settings.md#interfazea) orrian daude.

## Zerbait gaizki doanean

| Aukera | Zer egiten duen |
|---|---|
| `--on-error dialog` | Ustekabeko errore batek bere xehetasunekin koadro bat erakusten du, eta jarraitu dezakezu |
| `--on-error crash` | Ustekabeko errore batek Navigator uzten du eta bere xehetasunak inprimatzen ditu |

Edonola ere errorea `errors.log` fitxategian gehitzen da, datu-basearen ondoan: `~/.local/state/navigator` karpetan, edo `--database` aukerak izendatzen duen karpetan. Ezarpenen [Sistema](settings.md#sistema) orriak aukera bera du.

## Navigator barruan

Navigator-en komando-lerro propioan `nav` idazteak ez du bigarren kopia bat abiarazten: Navigator dagoeneko exekutatzen ari dela eta `Ctrl+O` teklak hartara itzultzen duela esaten du.
