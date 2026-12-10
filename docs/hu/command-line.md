# A Navigator indítása

A parancs neve `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

A `LEFT` és a `RIGHT` az a két könyvtár, amelyben a két panel megnyílik. Ha csak egyet ad meg, mindkét panel ott
nyílik meg; ha egyet sem, mindkettő az aktuális könyvtárban. Bármelyik lehet egy lemezen kívüli hely címe is,
például `sftp://user@host/dir` vagy `trash:///`, illetve egy [bővítmény](plugins.md) által hozzáadott cím, például `ftp://host/`; lásd
[Helyek a lemezen kívül](drives.md).

A parancssorban megadott kapcsoló csak az adott munkamenetre érvényes. Elsőbbséget élvez a
[beállításokkal](settings.md) szemben, és sosem íródik vissza beléjük.

## Fájlok és helyek

| Kapcsoló | Mit csinál |
|---|---|
| `-e FILE`, `--edit FILE` | Induláskor megnyitja a fájlt a [szerkesztőben](editor.md). Több fájlhoz adja meg többször. A még nem létező név mentéskor jön létre |
| `--config PATH` | A beállításokat a `~/.config/navigator/navigator.ini` helyett egy másik fájlból olvassa és abba menti |
| `--database PATH` | Az előzményeket és a könyvjelzőket a `~/.local/state/navigator/navigator.db` helyett egy másik fájlban tárolja |
| `--version` | Kiírja a verziót és azt, hogy a Navigator melyik példánya van telepítve, majd kilép |

A `navigator.ini` mellett lévő fájlok -- a [felhasználói menü és a fájltársítások](user-menu.md), a
billentyűkiosztások, a paletták -- nem költöznek a `--config` kapcsolóval: a `~/.config/navigator` könyvtárban
maradnak.

## Színek és karakterek

| Kapcsoló | Mit csinál |
|---|---|
| `--theme NAME` | Másik színsémát használ |
| `--list-themes` | Kiírja a színsémák nevét, majd kilép |
| `--palette dos` | Minden színt úgy mutat, ahogy a DOS Navigator VGA-kártyája mutatta, a terminál saját színsémájától függetlenül |
| `--palette terminal` | A tizenhat színt a terminál saját színsémájára bízza |
| `--reprogram-palette` | A Navigator futása alatt a terminál tizenhat színét a DOS színeire állítja, olyan terminálhoz, amelynek másképp nem adhatók meg színek |
| `--colors DEPTH` | Hány színt mutat a terminál: `mono`, `8`, `16`, `256` vagy `truecolor`. Az `auto` a `$COLORTERM` és a `$TERM` alapján dönt |
| `--glyphs SET` | Milyen karaktereket rajzol a terminál betűkészlete: az `ascii` `+` és `-` jelekkel rajzolja a kereteket, a `unicode` vonalas kereteket rajzol, a `nerd` minden fájlnév mellé ikont is tesz egy Nerd Font betűkészlethez. Az `auto` megpróbálja kitalálni |
| `--marks LOOK` | Hogyan néznek ki a jelölőnégyzetek és a választógombok: a `dos` `[X]` és `(•)`, a `brackets` `[✓]` és `(●)`, a `boxes` zárójelek nélküli |
| `--charset NAME` | Egy nem UTF-8 terminál karakterkészlete, például `koi8-r`, `cp866` vagy `iso8859-2`. Nélküle a területi beállítás (locale) karakterkészlete érvényes |
| `--graphics HOW` | Hogyan rajzol képet a megjelenítő: `kitty`, `sixel`, vagy `none`, amely a kép bájtjait mutatja. Nélküle a terminált kérdezi meg |
| `--no-dim-modal` | Teljes színben hagyja azt, ami egy párbeszédablak mögött van, halványítás helyett; a `--dim-modal` visszakapcsolja |

A [Billentyűk és színek](customizing.md#színek) oldalon többet olvashat a témákról.

## Nyelv és írásirány

| Kapcsoló | Mit csinál |
|---|---|
| `--language CODE` | A feliratok és üzenetek nyelve, például `lv`, `ru`, `ja` vagy `en`. Nélküle a beállítások *Nyelv* értéke érvényes, különben a `$LANG` |
| `--direction auto` | Tükrözi a képernyőt, ha a nyelvet jobbról balra írják, mint a hébert vagy az arabot. A kapcsoló nélkül a beállítások *Szöveg iránya* értéke érvényes, amely kezdetben ez |
| `--direction rtl` | A nyelvtől függetlenül tükrözi a képernyőt, hogy jobbról balra olvasható legyen |
| `--direction ltr` | Sosem tükrözi a képernyőt |
| `--bidi app` | A Navigator maga rendezi el a jobbról balra írt szöveget, mielőtt elküldi. A kapcsoló nélkül felismeri a terminált, és kiválasztja a megfelelő módot |
| `--bidi words` | Minden jobbról balra írt szót megfordítva küld, egy olyan terminálnak, mint a kitty, amely ismét megfordítja |

Ugyanezek a lehetőségek a beállítások [Felület](settings.md#felület) oldalán is megtalálhatók.

## Ha valami elromlik

| Kapcsoló | Mit csinál |
|---|---|
| `--on-error dialog` | Egy váratlan hiba a részleteit tartalmazó párbeszédablakot nyit, és folytathatja a munkát |
| `--on-error crash` | Egy váratlan hiba kilépteti a Navigatort, és kiírja a részleteit |

A hiba mindkét esetben bekerül az `errors.log` fájlba, az adatbázis mellé: a `~/.local/state/navigator`
könyvtárba, vagy abba a könyvtárba, amelyet a `--database` megnevez. A beállítások [Rendszer](settings.md#rendszer)
oldalán ugyanez a választás található.

## A Navigatoron belül

Ha a Navigator saját parancssorába a `nav` parancsot gépeli, nem indul el egy második példány: azt írja ki, hogy a
Navigator már fut, és hogy a `Ctrl+O` visszavisz hozzá.
