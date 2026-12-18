# Reversi

Een bordspel voor twee kanten, donker en licht. Speel tegen de computer, of tegen iemand anders aan hetzelfde
toetsenbord. Kies `≡ > Spellen > Reversi`.

## De regels

Elke zet legt een schijf van uw kleur op een leeg veld, zo dat die een rechte lijn (horizontaal, verticaal of
diagonaal) van schijven van de andere kant insluit tussen zichzelf en een andere schijf van u. Elke ingesloten schijf
wordt omgedraaid naar uw kleur. Donker begint. Een kant die geen zet heeft, past; wanneer geen van beide kanten kan
zetten, is het spel afgelopen en wint de kant met de meeste schijven.

## Spelen

De velden waarop u kunt zetten, zijn gemarkeerd met een kleine stip.

| Toets | Wat hij doet |
|---|---|
| Pijltoetsen | Verplaatsen de cursor |
| `Enter`, `Space` | Speelt op het veld van de cursor |
| `Ctrl+Z`, `Alt+Backspace` | Ongedaan maken: tegen de computer, terug tot uw laatste zet |
| `F2` | Een nieuw spel |
| `F4` | Uw resultaten tegen de computer |
| `F5` | Instellen |
| `Esc` | Sluit het venster |

Een klik op een veld speelt daar. De schijven van elke kant worden boven het bord geteld. Eronder zegt het venster
wie aan zet is, welk veld de computer speelde, wanneer een kant past en wie gewonnen heeft. De laatste zet van de
computer wordt op een andere kleur getoond.

## Resultaten

De partijen die u tegen de computer hebt gewonnen, verloren en gelijkgespeeld, worden per sterkte bewaard.

## Instellen

| Keuze | Wat hij doet |
|---|---|
| Tegenstander | De computer, of Iemand anders (u speelt om beurten aan het toetsenbord) |
| Sterkte | Makkelijk (kijkt één zet vooruit, en heeft niet altijd gelijk), Normaal (drie zetten vooruit), Sterk (denkt tot een seconde per zet, zo ver vooruit als hij komt) |
| U speelt | Donker, dat begint, of Licht |

OK begint een nieuw spel. Ze worden in `navigator.ini` bewaard onder `[plugin_reversi]`.
