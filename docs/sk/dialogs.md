# Dialógové okná

Dialógové okno drží klávesnicu, kým ho nezatvoríte.

## Klávesy v dialógovom okne

| Kláves | Čo robí |
|---|---|
| `Tab`, `Shift+Tab` | Prejdú na nasledujúci alebo predchádzajúci ovládací prvok |
| `Alt` a zvýraznené písmeno | Prejdú na ovládací prvok s týmto písmenom |
| `Enter` | Stlačí predvolené tlačidlo, označené šípkami |
| `Esc` | Zatvorí okno bez toho, aby sa čokoľvek vykonalo |
| `Space` | Začiarkne políčko alebo vyberie prepínač |
| `Down` na riadku so znakom `↓` vedľa neho | Otvorí históriu riadka |
| `F1` | Zobrazí pomoc k tomuto oknu |

V zozname histórie `Enter` prevezme položku a `Del` ju zabudne.

## Výber súboru

Viaceré príkazy žiadajú súbor tým istým oknom: názov na riadku a pod ním súbory a adresáre skúmaného miesta.

![Okno Otvoriť súbor: riadok pre názov, vľavo adresáre a vpravo súbory](shots/file-dialog.svg)

- *Názov* je názov súboru. Môžete napísať celú cestu. Názov s `*` alebo `?`, alebo názov adresára, vypíše
  tieto súbory namiesto toho, aby jeden vybral.
- *Súbory* vypíše súbory, ktoré zodpovedajú. Písanie písmen tam nájde názov, ktorý nimi začína.
- *Adresáre* vypíše adresáre; `Enter` na niektorom doň vstúpi.
- Pole dole ukazuje cestu a veľkosť a dátum súboru pod kurzorom.
- *OK*, alebo `Enter` na súbore, ho vyberie.

`Left` a `Right` prechádzajú medzi zoznamami a tlačidlami.
