# Kasutajamenüü ja failiseosed

## Kasutajamenüü

`F2` avab teie enda käskude menüü. Navigator otsib faili nimega `.navigator-menu.ini` paneeli kataloogist ja
igast selle kohal olevast kataloogist; see on *kohalik* menüü. Kui seda pole, kasutab see *globaalset* menüüd,
`menu.ini` Navigatori seadistuskataloogis.

![Navigatoriga kaasas olev kasutajamenüü: neli käsku ja viis alammenüüd](shots/user-menu.svg)

Menüüs vahetab `F2` kohaliku ja globaalse menüü vahel ning `F4` avab näidatud menüü redaktoris. *Valikud >
Globaalse menüü määratlus* ja *Kohaliku menüü määratlus* muudavad neid samuti.

### Menüü kirjutamine

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` on menüükäsk. Selle all olevad taandega read on sama menüükäsu lisakäsud.
- `[Name]` alustab alammenüüd ja `[Name/Inner]` selle sees olevat.
- Rida, kus on ainult `-`, on eraldaja.
- `~` tähe ees teeb sellest menüükäsu kiirklahvi. Pealdis, mis algab `F1` kuni `F12` ja tühikuga, valitakse selle
  klahviga.

Need tähistavad kursori all olevat faili aktiivses paneelis:

| Kirjutate | Sellest saab |
|---|---|
| `!` | Nimi ilma laiendita |
| `.!` | Laiend koos punktiga |
| `!.!` | Kogu nimi |
| `!\` | Kataloog, lõpus `/` |
| `!/` | Kataloog ilma lõpu `/`-ta |
| `!!` | Märk `!` |

Samad `$`-iga `!` asemel tähistavad faili teises paneelis, seega kirjutage oma `$` jaoks `$$`. `%1` on fail,
mis loetleb aktiivse paneeli märgitud nimed, ja `%2` teise paneeli omad.

`%3` kuni `%9` on sõnad, mida teilt menüükäsu käivitamisel küsitakse. Rida `<Title` annab küsimusele pealkirja
ja `<=text` täidab vastuse, millest alustada.

Nimed pannakse kestale vajaduse korral jutumärkidesse, seega ärge pange neid ise jutumärkidesse. Käsud
käivitatakse konsooli kestas, justkui oleksite need ise tippinud.

## Failiseosed

Veel viis seadistuskataloogi faili ütlevad, kuidas iga liiki faili käsitletakse. Igaühes on iga failimaski jaoks
jaotis.

| Fail | Mida see otsustab | Kust muudetakse |
|---|---|---|
| `extensions.ini` | Mida `Enter` failil käivitab | *Valikud > Muuda laiendite faili* |
| `viewers.ini` | Mida `F3` vaaturi asemel käivitab | *Valikud > Vaaturid* |
| `editors.ini` | Mida `F4` redaktori asemel käivitab | *Valikud > Redaktorid* |
| `quickrun.ini` | Mida käivitavad `Ctrl+Shift+F1` kuni `Ctrl+Shift+F10` | *Valikud > Muuda Quick run faili* |
| `highlight.ini` | Kuidas redaktor ja vaatur faili värvivad, ning redaktori valikud sellele | *Valikud > Muuda esiletõstu faili* |

`Alt+F3` kasutab alati Navigatori enda vaaturit. `Alt+F4` kasutab `editors.ini` programmi, kui `F4` kasutab
Navigatori redaktorit, ja vastupidi; vt [redaktor](editor.md#faili-avamine). Iga fail kirjutatakse näidetega
Navigatori esimesel käivitamisel. `highlight.ini` on kirjeldatud jaotises [Süntaksi
esiletõstmine](editor.md#süntaksi-esiletõst).
