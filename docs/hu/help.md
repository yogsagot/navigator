# Súgó a súgóhoz

Az `F1` ezt a kézikönyvet annál az oldalnál nyitja meg, amely arról szól, amit éppen csinál. Az oldalak hivatkoznak
egymásra: a hivatkozások saját színükkel látszanak, és mindig egyikük a kiválasztott.

![A Súgó ablak: egy oldal a címsorával, egy bekezdéssel és egy billentyűtáblázattal, a jobb oldali kereten a görgetősávval](shots/help-window.svg)

## Súgó ott, ahol van

Az `F1` mindenhol működik, és arról nyit meg oldalt, aminél a billentyűzet van:

- egy párbeszédablakban az arról a párbeszédablakról szóló szakaszt. Sok párbeszédablakban egy *Súgó* gomb is
  ugyanezt teszi;
- egy nyitott menüben a kiemelt menüpontról vagy a menüjéről szóló oldalt;
- egy ablakban, például a megjelenítőben, a szerkesztőben vagy a számológépben, az ablak oldalát;
- a paneleken a panelekről szóló oldalt.

Ahol egyik oldal sem szól arról, amit csinál, a [tartalomjegyzék](README.md) nyílik meg. Az `Esc` bezárja a Súgót,
és ott hagyja, ahol volt, nyitva maradt menüvel, ha volt nyitva menü. Amíg a konzolban egy program fut, az `F1` azé
a programé.

## Billentyűk

| Billentyű | Mit tesz |
|---|---|
| `Tab` | A következő hivatkozás kiválasztása |
| `Shift+Tab` | Az előző hivatkozás kiválasztása |
| `Enter` | Ugrás a kiválasztott hivatkozásra |
| `Alt+F1` | Vissza oda, ahonnan jött |
| `Shift+F1` | A [tartalomjegyzék](README.md) megnyitása |
| `F1` | Ennek az oldalnak a megnyitása |
| `Up`, `Down`, `PgUp`, `PgDn`, `Home`, `End` | Az oldal görgetése |
| `Left`, `Right` | Vízszintes görgetés, ha egy kódsor szélesebb az ablaknál |
| `Alt+Z` | Az ablak nagyítása a teljes képernyőre, és vissza |
| `Ctrl+F5` | Az ablak mozgatása és átméretezése: a nyilak mozgatják, a `Shift` és a nyilak átméretezik, az `Enter` ott hagyja, az `Esc` visszateszi |
| `Esc` | A Súgó bezárása |

Ezek a billentyűk módosíthatók: Beállítások > Konfiguráció > Billentyűkiosztás, a *Súgóablak* szakaszban.

## Az egér

Kattintson egy hivatkozásra, hogy odaugorjon. A görgő görgeti az oldalt, és az ablak jobb szélén lévő sáv is, ha az
oldal hosszabb az ablaknál. Annak az oldalnak, amelyen egy kódsor szélesebb az ablaknál, az alsó szélén is van sáv;
a `Shift` és a görgő vízszintesen görget.

## Hivatkozások más webhelyekre

A kézikönyvből kivezető, egy webhelyre mutató hivatkozást a Navigator nem követ. A terminálja megnyithatja: a
legtöbb terminálban tartsa lenyomva a `Ctrl` billentyűt, és kattintson rá.
