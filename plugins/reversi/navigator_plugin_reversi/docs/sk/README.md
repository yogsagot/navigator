# Reversi

Stolová hra pre dve strany, tmavé a svetlé. Hrajte proti počítaču alebo proti ďalšiemu človeku pri tej istej
klávesnici. Zvoľte `≡ > Hry > Reversi`.

## Pravidlá

Každým ťahom položíte kameň svojej farby na prázdne políčko tak, aby medzi sebou a ďalším vaším kameňom uzavrel
priamu líniu (vodorovnú, zvislú alebo uhlopriečnu) kameňov druhej strany. Každý uzavretý kameň sa otočí na vašu
farbu. Prvé ťahajú tmavé. Strana, ktorá nemá ťah, pasuje; keď nemôže ťahať ani jedna strana, hra sa končí a vyhráva
strana s viac kameňmi.

## Ako hrať

Políčka, na ktoré môžete ťahať, sú označené malou bodkou.

| Kláves | Čo robí |
|---|---|
| Šípky | Posúvajú kurzor |
| `Enter`, `Space` | Ťahá na políčko pod kurzorom |
| `Ctrl+Z`, `Alt+Backspace` | Späť: proti počítaču až po váš posledný ťah |
| `F2` | Nová hra |
| `F4` | Vaša bilancia proti počítaču |
| `F5` | Nastavenie |
| `Esc` | Zatvorí okno |

Kliknutie na políčko ťahá naň. Kamene každej strany sa počítajú nad doskou. Pod ňou okno hovorí, kto je na ťahu,
na ktoré políčko ťahal počítač, kedy strana pasuje a kto vyhral. Posledný ťah počítača je zobrazený inou farbou.

## Výsledky

Partie, ktoré ste proti počítaču vyhrali, prehrali a remizovali, sa uchovávajú pre každú silu.

## Nastavenie

| Voľba | Čo robí |
|---|---|
| Súper | Počítač alebo ďalší človek (pri klávesnici sa striedate) |
| Sila | Ľahký (pozerá o jeden ťah dopredu a nemá vždy pravdu), Normálny (o tri ťahy dopredu), Ťažký (premýšľa až sekundu na ťah, tak ďaleko dopredu, ako stihne) |
| Hráte za | Tmavé, ktoré ťahajú prvé, alebo Svetlé |

OK spustí novú hru. Uchovávajú sa v `navigator.ini` v sekcii `[plugin_reversi]`.
