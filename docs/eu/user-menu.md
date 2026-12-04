# Erabiltzaile-menua eta fitxategi-elkarteak

## Erabiltzaile-menua

`F2` teklak zure komandoen menu bat irekitzen du. Navigator-ek `.navigator-menu.ini` izeneko fitxategi bat bilatzen du panelaren karpetan eta gainean dauden karpeta guztietan; hori da menu *lokala*. Bat ere ez dagoenean menu *globala* erabiltzen du, Navigator-en konfigurazio-karpetako `menu.ini` fitxategia.

![Navigator-ek ekartzen duen erabiltzaile-menua: lau komando eta bost azpimenu](shots/user-menu.svg)

Menuan, `F2` teklak menu lokalaren eta globalaren artean aldatzen du, eta `F4` teklak erakusten ari dena editorean irekitzen du. *Aukerak > Menu globalaren definizioa* eta *Menu lokalaren definizioa* aukerek ere editatzen dituzte.

### Menu bat idaztea

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` sarrera bat da. Haren azpiko koskadun lerroak sarrera beraren komando gehiago dira.
- `[Name]` azpimenu bat hasten du, eta `[Name/Inner]` haren barruko bat.
- `-` bakarrik duen lerro bat bereizlea da.
- Letra baten aurreko `~` karaktereak sarreraren laster-tekla bihurtzen du letra hori. `F1` - `F12` eta zuriune batekin hasten den izenburua tekla horrekin aukeratzen da.

Hauek panel aktiboko kurtsorearen azpiko fitxategiaren ordezkoak dira:

| Idazten duzuna | Zer bihurtzen den |
|---|---|
| `!` | Izena, luzapenik gabe |
| `.!` | Luzapena, puntuarekin |
| `!.!` | Izen osoa |
| `!\` | Karpeta, `/` karakterearekin amaituta |
| `!/` | Karpeta, amaierako `/` gabe |
| `!!` | `!` bat |

`!` karakterearen ordez `$` idatziz gauza bera da beste paneleko fitxategiarentzat, beraz idatzi `$$` zure `$` propiorako. `%1` panel aktiboko markatutako izenak zerrendatzen dituen fitxategi bat da, eta `%2` beste paneleko izenak.

`%3` - `%9` sarrera exekutatzen denean galdetzen zaizkizun hitzak dira. `<Title` lerro batek galderari izenburu bat ematen dio, eta `<=text` lerro batek hasteko erantzun bat betetzen du.

Izenak shell-erako komatzen dira behar duten lekuan, beraz ez jarri komatxorik haien inguruan. Komandoak kontsolako shell-ean exekutatzen dira, zuk idatzi izango bazenu bezala.

## Fitxategi-elkarteak

Konfigurazio-karpetako beste bost fitxategik fitxategi mota bakoitza nola tratatzen den adierazten dute. Bakoitzak fitxategi-maskara bakoitzeko atal bat du.

| Fitxategia | Zer erabakitzen duen | Hemendik editatzen da |
|---|---|---|
| `extensions.ini` | Fitxategi baterako `Enter` teklak zer exekutatzen duen | *Aukerak > Editatu luzapen-fitxategia* |
| `viewers.ini` | Ikustailearen ordez `F3` teklak zer exekutatzen duen | *Aukerak > Ikustaileak* |
| `editors.ini` | Editorearen ordez `F4` teklak zer exekutatzen duen | *Aukerak > Editoreak* |
| `quickrun.ini` | `Ctrl+Shift+F1` - `Ctrl+Shift+F10` teklek zer exekutatzen duten | *Aukerak > Editatu abio azkarreko fitxategia* |
| `highlight.ini` | Editoreak eta ikustaileak fitxategi bat nola koloreztatzen duten, eta editorearen aukerak berarentzat | *Aukerak > Editatu nabarmentze-fitxategia* |

`Alt+F3` teklak beti Navigator-en ikustailea erabiltzen du. `Alt+F4` teklak `editors.ini` fitxategiko programa erabiltzen du `F4` teklak Navigator-en editorea erabiltzen duen bitartean, eta alderantziz; ikus [editorea](editor.md#fitxategi-bat-irekitzea). Fitxategi bakoitza adibideekin idazten da Navigator lehenengo aldiz abiarazten denean. `highlight.ini` fitxategia [Sintaxiaren nabarmentzea](editor.md#sintaxi-nabarmentzea) atalean deskribatzen da.
