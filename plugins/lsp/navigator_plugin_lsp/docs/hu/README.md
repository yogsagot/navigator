# Nyelvi kiszolgálók

A nyelvi kiszolgáló olyan program, amely egy nyelvet ért -- Pythont, C-t, Rustot, Gót, TypeScriptet és másokat --,
és megmondja, mi a hiba egy szövegben, miközben írják. Ha a *Szerkesztés > Beállítások > Nyelvi kiszolgáló* be van
kapcsolva, a szerkesztő megnyitja a szöveget a fájl fajtájához tartozó kiszolgálón, elküldi neki, amit gépel, és
aláhúzza, amit a kiszolgáló jelez. Ha a *Sorszámok* be van kapcsolva, a szám melletti jel mutatja a sort: hiba,
figyelmeztetés vagy megjegyzés.

A kiszolgáló a szövegben szereplő neveket is ismeri: hol van mindegyik definiálva, hol használják, és mi az.

| Billentyű | Mit csinál |
|---|---|
| `Alt+Down` | Ugrás a következő problémára, a végén körbe az elsőre; az üzenete futólag megjelenik |
| `Alt+Up` | Ugrás az előzőre |
| `F12` | Ugrás oda, ahol a kurzor alatti név definiálva van, és ha másik fájlban van, megnyitja -- projektben (a *projects* bővítménnyel) a projekt ablakának egy lapján; ha több hely van, egy párbeszédablak kínálja fel őket |
| `Shift+F12` | Minden hely, ahol a kurzor alatti nevet használják, egy párbeszédablakban; az egyiket kiválasztva odaugrik |
| `Ctrl+Alt+Left` | Vissza oda, ahonnan az utolsó `F12` vagy hivatkozás elvitte; ismét megnyomva az azt megelőzőre |
| `Ctrl+Shift+I` | Amit a kiszolgáló a kurzor alatti névről mond -- a típusa, a dokumentációja --, mellette, a következő billentyűig |
| `Ctrl+Space` | A kurzorhoz illeszthető nevek egy párbeszédablakban alatta; gépeléssel szűkül a lista, az `Enter` a kiválasztottat teszi az elkezdett név helyére. Ha csak egy van, azonnal bekerül |
| `Ctrl+Shift+Space` | A hívás, amelyben a kurzor áll: a paraméterei, a gépelés alatt álló kiemelve |
| `Ctrl+Alt+L` | A szöveg elrendezése úgy, ahogyan a kiszolgáló teszi: behúzások, szóközök, sortörések. Kijelölt blokk esetén csak annak sorai, ha a kiszolgáló képes rá |
| `Shift+F6` | A kurzor alatti név átnevezése: bekéri az új nevet, majd mindenhol megváltoztatja, ahol használják |
| `Alt+Enter` | Amit a kiszolgáló itt felajánl -- a kurzor alatti probléma javítása, az importok rendezése -- egy párbeszédablakban; az egyiket kiválasztva végrehajtja |

Amit ezek megváltoztatnak, az a szerkesztőben változik meg, sosem közvetlenül a lemezen: ha a változás olyan fájlt
érint, amely nincs megnyitva, az a saját ablakában nyílik meg, a szöveg megváltoztatva és mentetlenül, így
megnézheti és mentheti -- vagy ott visszavonhatja, fájlonként egy lépésben. Ha egy kiegészítéshez import kell, azt
is magával hozza, ugyanabban a visszavonási lépésben.

Mindez részben magától is megjelenik gépelés közben: egy `.` után megnyílik a nevek listája, egy `(` után pedig a
hívás paraméterei a kurzor mellett látszanak, és a vesszők begépelésekor egyikről a másikra követik -- hogy mely
karakterek váltják ki ezt, azt a kiszolgáló dönti el.

Mindegyik megtalálható a *Szerkesztés > Nyelvi kiszolgáló* menüben, és a szövegben jobb kattintásra a *Nyelvi
kiszolgáló eszközei* menüben, a *Problémák* menüponttal (`Ctrl+Alt+P`) együtt, amely egy párbeszédablakban minden
problémát felsorol, hogy egyet kiválaszthasson. Ha az egeret egy aláhúzott szón tartja, annak üzenete is megjelenik.
A `Ctrl+Shift+I` és a `Ctrl+Shift+Space` csak olyan terminálban jut el a Navigatorhoz, amely ismeri a kitty
billentyűzetprotokollt; máshol használja a menüt.

Egy új szerkesztőben a beállítás ki van kapcsolva; a *Beállítások > Beállítások > Nyelvi kiszolgáló*
párbeszédablak *Nyelvi kiszolgáló* jelölőnégyzete mindegyikben bekapcsolja. Hogy melyik fájlhoz melyik kiszolgáló
fut, azt az `lsp.ini` adja meg a `navigator.ini` mellett, amelyet a *Beállítások > Nyelvi kiszolgálófájl
szerkesztése* nyit meg:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Minden szakasz egy [fájlmaszk](../panels.md#fájlmaszkok); az első, amely illeszkedik a fájlra, választja ki a
  kiszolgálót.
- A `command` a kiszolgáló parancssora. Ha üres vagy `none`, azokhoz a fájlokhoz nincs kiszolgáló.
- A `language` a nyelv neve, ahogyan a kiszolgálók ismerik.
- A `roots` azokat a fájlokat vagy mappákat nevezi meg, amelyek egy projekt legfelső mappáját jelölik; a fájl
  mappájától felfelé keresi őket. Egy kiszolgáló projektenként egyszer indul, a projekt minden fájlja közösen
  használja, és egy perccel az utolsó fájl bezárása után leáll.

A fájl felsorolja a szokásos kiszolgálókat: `pylsp`, `clangd`, `rust-analyzer`, `gopls`,
`typescript-language-server`, `bash-language-server`, `lua-language-server` és `jdtls`. Ezek nem részei a
Navigatornak: telepítse azokat, amelyekre szüksége van. A nem telepített kiszolgálóról egyszer szól, amikor egy fájl
először kéri. Csak a lemezen lévő fájlok nyílnak meg kiszolgálón; a távoli meghajtón vagy archívumban lévő fájl
szerkesztése a korábbiak szerint történik.
