# Fotky

Zásuvný modul photos ukazuje v panelech, co o obrázku říkají jeho údaje EXIF, přejmenovává obrázky podle toho, kdy byly pořízeny, a upravuje mnoho obrázků najednou. Potřebuje Pillow, knihovnu Pythonu pro práci s obrázky (`pip install Pillow`); bez ní jsou příkazy šedé a říkají to.

## V panelech

Okno *Nastavení sloupců* (`Alt+K`) nabízí pro podrobné zobrazení tři sloupce, zpočátku vypnuté:

| Sloupec | Co ukazuje |
|---|---|
| *Pořízeno* | Kdy byl obrázek pořízen, jak to zaznamenal fotoaparát |
| *Fotoaparát* | Výrobce a model fotoaparátu |
| *Pixely* | Šířku a výšku obrázku tak, jak je vidět (obrázek, který fotoaparát zaznamenal jako otočený, se ukazuje otočený) |

`Alt+B` (pořadí řazení) nabízí *podle data pořízení*: obrázky od nejstaršího, pak soubory, které neříkají, kdy byly pořízeny.

Obrázky se čtou jen tehdy, je-li zobrazen některý z těchto sloupců nebo je panel seřazen podle data pořízení, takže v adresáři, kde je nepoužíváte, modul nic nestojí. Čtou se obrázky JPEG, TIFF, PNG, WebP a (se zásuvnými moduly Pillow pro ně) HEIC a AVIF.

## Přejmenování podle data pořízení

Označte obrázky a zvolte `Nástroje > Zásuvné moduly > Fotky (EXIF) > Přejmenovat podle data pořízení...` nebo tutéž položku v místní nabídce obrázku (pod *Zásuvné moduly*). Otevře se okno hromadného přejmenování (`Alt+A`) s datem pořízení každého obrázku jako jeho časem a s maskou názvu `[Y]-[M]-[D]_[h][m][s]`, takže z `IMG_4021.jpg` se stane `2026-07-14_183302.jpg`. Vše, co okno umí, je k dispozici: změňte masku (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), prohlédněte si každý nový název dřív, než se cokoli přejmenuje, a přejmenování vraťte pomocí `Ctrl+Z`. Obrázek, který neříká, kdy byl pořízen, použije čas svého souboru.

Maska, se kterou jste zde začali, se neuloží jako vlastní maska okna: příští `Alt+A` začne tím, co jste v něm použili naposledy.

## Úprava obrázků

Označte obrázky a zvolte `Nástroje > Zásuvné moduly > Fotky (EXIF) > Upravit obrázky...`:

| Volba | Co dělá |
|---|---|
| *Narovnat* | Otočí každý obrázek podle toho, jak byl podle záznamu fotoaparátu držen, aby se všude zobrazoval správně |
| *Zmenšit* | Zmenší obrázek, jehož delší strana přesahuje zadaný počet pixelů; menší zůstane, jak je |
| *Odstranit metadata* | Vynechá EXIF (fotoaparát, nastavení, místo pořízení) a barevný profil. Udělejte to, než obrázky sdílíte |
| *Zachovat časy souborů* | Nové soubory si ponechají časy změny originálů |
| *Formát souboru* | Uloží jako JPEG, PNG, WebP nebo TIFF, nebo každý v jeho vlastním formátu |
| *Kvalita* | Pro JPEG a WebP: 95 se od originálu sotva rozezná, nižší je menší |
| *Zapsat* | Přes originály, nebo jako nové soubory s příponou přidanou k názvu (`photo_edited.jpg`) |

Každé nové uložení JPEG trochu sníží kvalitu, ať je zvoleno cokoli. Převod do jiného formátu zapíše nový soubor (`photo.png`) a originál ponechá. Každý obrázek se zapíše celý, nebo vůbec: ten, který selže, je na konci vypsán a ostatní se dokončí.
