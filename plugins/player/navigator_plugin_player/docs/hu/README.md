# Lejátszó

A player bővítmény munka közben a háttérben zenét játszik: jelöljön ki dalokat vagy egész könyvtárakat egy panelen,
és játssza le őket, a sort pedig egy kis ablak mutatja. Az [mpv](https://mpv.io) programot használja, amelynek
telepítve kell lennie (`mpv` csomag); nélküle a parancsok szürkék, és ezt jelzik is.

## Lejátszás

`Eszközök > Bővítmények > Lejátszási várólista`, vagy egy hangfájl vagy könyvtár jobb gombos menüje (a *Bővítmények*
alatt):

| Parancs | Mit csinál |
|---|---|
| *Kijelöltek lejátszása* | Azonnal lejátssza a kijelölt fájlokat (vagy a kurzor alattit) a sorban állók helyett |
| *Hozzáadás a sorhoz* | A sorban állók után teszi őket; ha semmi nem szól, lejátssza őket |
| *Lejátszó megjelenítése* | Megnyitja a sor ablakát |
| *Megállítás* | Leállítja a lejátszást, és kiüríti a sort |

Egy könyvtár egészében szól, mindazzal együtt, ami benne van. A lejátszási listák (`.m3u`, `.pls`, `.cue`) úgy
szólnak, ahogy a lista szerint következnek.

## A lejátszó

Az ablak mutatja, mi szól, hol tart, a hangerőt és a sort (`▶` jelöli az éppen szóló számot). Bezárása után a zene
tovább szól; a *Lejátszó megjelenítése* újra megnyitja. Billentyűi:

| Billentyű | Mit csinál |
|---|---|
| `Space` | Szünet, vagy folytatás |
| `Enter` | Lejátssza a kurzor alatti számot |
| `Ctrl+Right` / `Ctrl+Left` | Következő / előző szám |
| `Right` / `Left` | Előre / hátra tekerés (5 másodperc) |
| `Gray +` / `Gray -` | Hangerő fel / le |
| `Ins` | A panel kijelölését a sorhoz adja |
| `Del` | Eltávolítja a kurzor alatti számot a sorból |

Ugyanezek megtalálhatók az ablak *Lejátszó* menüjében, és másik billentyűhöz rendelhetők a
`Beállítások > Konfiguráció > Billentyűkiosztás` alatt.

## Amikor a Navigator kilép

A zene leáll. Ha a `stop_on_exit` ki van kapcsolva, tovább szól, és a következő Navigator ugyanazt a sort veszi át.

## Beállítások

A `navigator.ini` fájlban, a `[plugin_player]` alatt:

| Beállítás | Mit csinál |
|---|---|
| `enter_plays` | Az `Enter` egy hangfájlon lejátssza azt, az `extensions.ini` előírása helyett (kezdetben ki) |
| `stop_on_exit` | A zene leáll, amikor a Navigator kilép (kezdetben be) |
| `mpv_options` | Amivel az mpv elindul (kezdetben `--no-video`: csak hang) |
| `seek_seconds` | Mennyit teker a `Left` és a `Right` (5) |
