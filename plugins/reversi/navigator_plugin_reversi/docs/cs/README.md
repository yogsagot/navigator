# Reversi

Desková hra pro dvě strany, tmavé a světlé. Hrajte proti počítači, nebo proti dalšímu člověku u téže klávesnice.
Zvolte `≡ > Hry > Reversi`.

## Pravidla

Každý tah položí kámen vaší barvy na prázdné pole tak, aby sevřel přímou řadu (vodorovnou, svislou nebo úhlopříčnou)
kamenů druhé strany mezi sebou a dalším vaším kamenem. Každý sevřený kámen se otočí na vaši barvu. Začínají tmavé.
Strana, která nemá tah, pasuje; když nemůže táhnout žádná strana, hra končí a vyhrává strana s více kameny.

## Hraní

Pole, na která můžete táhnout, jsou označena malou tečkou.

| Klávesa | Co dělá |
|---|---|
| Šipky | Přesouvají kurzor |
| `Enter`, `Space` | Táhne na pole pod kurzorem |
| `Ctrl+Z`, `Alt+Backspace` | Zpět: proti počítači až k vašemu poslednímu tahu |
| `F2` | Nová hra |
| `F4` | Vaše bilance proti počítači |
| `F5` | Volby |
| `Esc` | Zavře okno |

Klepnutí na pole táhne tam. Kameny každé strany se počítají nad deskou. Pod ní okno ukazuje, kdo je na tahu, na které
pole táhl počítač, kdy některá strana pasuje a kdo vyhrál. Poslední tah počítače je zobrazen na jiné barvě.

## Výsledky

Hry, které jste proti počítači vyhráli, prohráli a remizovali, se uchovávají pro každou sílu zvlášť.

## Volby

| Volba | Co dělá |
|---|---|
| Soupeř | Počítač, nebo další člověk (u klávesnice se střídáte) |
| Síla | Lehký (dívá se o jeden tah dopředu a nemá vždy pravdu), Normální (tři tahy dopředu), Těžký (přemýšlí až sekundu na tah, tak daleko dopředu, jak stihne) |
| Hrajete za | Tmavé, které táhnou první, nebo Světlé |

OK začne novou hru. Ukládají se v `navigator.ini` v sekci `[plugin_reversi]`.
