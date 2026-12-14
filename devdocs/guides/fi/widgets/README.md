<!-- source: 89d12b181222 -->
# Widgetesittely

Jokainen navkitin ja navml:n yhteinen widget, kukin omalla sivullaan: miltä se näyttää, miten se esitellään
`.nml`-kielellä, miten se rakennetaan Pythonilla, sekä sen ominaisuudet, tapahtumat ja näppäimet. Kuvat piirtää
`tools/widget_shots.py` kunkin sivun omasta Python-esimerkistä Navigatorin oletusteemassa.

Lue ensin [Valintaikkunat ja ohjausobjektit](../09-dialogs-and-controls.md) ja
[Widgetit Pythonista](../11-widgets-from-python.md), niin näet, miten nämä sopivat yhteen.

## Teksti ja painikkeet

- [StaticText](static-text.md) -- teksti, joka ei koskaan saa kohdistusta, rivitettynä tai ei
- [Label](label.md) -- teksti, jonka merkitty kirjain siirtää kohdistuksen toiseen ohjausobjektiin
- [Button](button.md) -- painike: komento tai käsiteltävä napsautus
- [ButtonRow](button-row.md) -- valintaikkunan omat painikkeet keskitettyinä rivissä

## Syöttö

- [InputLine](input-line.md) -- yksi rivi muokattavaa tekstiä
- [Field](field.md) -- teksti, syöttörivi ja historiapainike rivissä
- [MaskedLine](masked-line.md) -- rivi, joka hyväksyy vain sen, minkä sen maski sallii
- [MaskedField](masked-field.md) -- maskattu rivi tekstineen
- [HexLine](hex-line.md) -- tavut heksadesimaaleina kirjoitettuina

## Valinnat

- [CheckBoxes](check-boxes.md) -- useita päälle/pois-kytkimiä, yksi bittiarvo
- [RadioButtons](radio-buttons.md) -- yksi valinta useista
- [ChoiceLine](choice-line.md) -- yksi valinta useista yhdellä rivillä näytettynä
- [ChoiceField](choice-field.md) -- valintarivi tekstineen
- [DropDown](drop-down.md) -- luettelo, joka avautuu rivin alle
- [ColorSelector](color-selector.md) -- edusta- ja taustaväri valittuina kuudestatoista

## Luettelot ja puut

- [ListViewer](list-viewer.md) -- vierivä luettelo kohdistimineen
- [TreeView](tree-view.md) -- puu, joka avaa ja sulkee haaransa
- [HistoryList](history-list.md) -- aiemmin kirjoitetut rivit ja niiden takana oleva `History`
- [FileList](file-list.md) -- hakemiston tiedostot tiedostovalintaikkunaa varten
- [FileDialog](file-dialog.md) -- tiedoston avaaminen tai tallentaminen

## Päivämäärät ja kellonajat

- [DateField](date-field.md) -- osina kirjoitettu päivämäärä ja kalenteripainike
- [DateButton](date-button.md) -- painike, joka avaa kalenterin alas, ja siinä oleva `Calendar`
- [TimeField](time-field.md) -- osina kirjoitettu kellonaika ja valitsinpainike
- [TimeButton](time-button.md) -- painike, joka avaa kellonajan valitsimen alas

## Valintaikkunat ja ryhmittely

- [Modal](modal.md) -- kehystetty ruutu, joka pitää näppäimistön itsellään, kunnes se sulkeutuu
- [Dialog](dialog.md) -- modaalinen ruutu, jossa on painikerivi ja vastaus
- [GroupBox](group-box.md) -- kehys tekstineen toisiinsa liittyvien ohjausobjektien ympärillä
- [ScrollBar](scroll-bar.md) -- palkki nuolineen ja liukuineen
- [TabView](tab-view.md) -- sivuja välilehtien takana, ja `TabPage`, joka on yksi niistä
- [TabStrip](tab-strip.md) -- pelkkä välilehtien rivi

## Asettelut

- [HorizontalLayout](horizontal-layout.md) -- lapset vierekkäin
- [VerticalLayout](vertical-layout.md) -- lapset allekkain
- [GridLayout](grid-layout.md) -- lapset riveissä ja sarakkeissa
- [DockLayout](dock-layout.md) -- lapset telakoituina reunoihin, yksi täyttää loput
- [StackLayout](stack-layout.md) -- lapset päällekkäin, yksi näkyvissä
- [Spacer](spacer.md) -- tyhjää tilaa, jota asettelu venyttää

## Ikkunat

- [Desktop](desktop.md) -- kerros, jolla ikkunat elävät
- [Window](window.md) -- kehystetty ikkuna, jota voi siirtää, jonka kokoa voi muuttaa ja jonka voi suurentaa
- [WindowList](window-list.md) -- avoimet ikkunat luettelona
- [WindowStrip](window-strip.md) -- avoimet ikkunat välilehtien rivinä
- [WindowManagerDialog](window-manager-dialog.md) -- valintaikkuna, joka luettelee, vaihtaa ja sulkee ikkunoita

## Valikot

- [MenuBar](menu-bar.md) -- valikkojen rivi sekä `SubMenu`, `MenuItem` ja `MenuLine`
- [MenuBox](menu-box.md) -- ruutu, jonka valikko avaa alas
- [PopupMenu](popup-menu.md) -- missä tahansa näytettävä valikko, joka vastaa valitulla kohdalla
- [ContextMenu](context-menu.md) -- hiiren oikean painikkeen valikko

## Palaute ja aika

- [ProgressBar](progress-bar.md) -- kuinka suuri osa työstä on tehty
- [Spinner](spinner.md) -- käynnissä oleva työ, jonka kestoa ei tiedetä
- [Toast](toast.md) -- lyhyt viesti, joka katoaa itsestään
- [Timer](timer.md) -- tikitys aina välillä, esiteltynä merkintäkielellä
- [OptionStrip](option-strip.md) -- kytkimiä kehyksen reunassa

## Oman rakentaminen

- [Control](control.md) -- jokaisen ohjausobjektin kantaluokka, johon valintaikkunan näppäimistö ulottuu
- [Cluster](cluster.md) -- valintaruutujen ja valintapainikkeiden kantaluokka
- [Widget](widget.md) -- navkitin kantaluokka kaikelle ruudulla olevalle
- [Tooltip](tooltip.md) -- widgetin päällä näytettävä vihje
