# Had

Veďte hada po poli k potrave. Každé sústo ho predĺži o jeden článok a prinesie body; náraz do steny alebo do seba
samého hru ukončí. Zvoľte `≡ > Hry > Had`.

## Ako hrať

Hra čaká na prvú šípku. Potom had pokračuje smerom, ktorým ste ho naposledy otočili:

| Kláves | Čo robí |
|---|---|
| Šípky | Otočenie. Dve rýchle otočenia sa zachovajú obe, takže aj tesné otočenie do protismeru vyjde; otočenie priamo dozadu sa ignoruje |
| `Space`, `F3` | Pauza alebo pokračovanie (šípka tiež pokračuje) |
| `F2` | Nová hra |
| `F4` | Najlepšie výsledky |
| `F5` | Nastavenie |
| `Esc` | Zatvorí okno |

Hra sa sama pozastaví vždy, keď sa prepnete do iného okna. Nad poľom sa zobrazuje skóre, dĺžka hada, rýchlosť
a doterajší rekord. Zaplňte celé pole a vyhráte.

## Bodovanie

Sústo prinesie toľko bodov, aká je rýchlosť (1 až 9), so stenami dvojnásobok: rýchlejšie a ťažšie hry prinášajú
viac.

## Najlepšie výsledky

Uchováva sa desať najlepších hier, zvlášť so stenami a bez nich. Hra, ktorá je dosť dobrá na zoznam, sa opýta na
vaše meno.

## Nastavenie

| Voľba | Čo robí |
|---|---|
| Rýchlosť | 1 (najpomalšie) až 9 |
| Steny | Zapnuté, okraj poľa ukončí hru. Žiadne, had vylezie na druhej strane (za polovičné body) |

OK spustí novú hru. Obe sa uchovávajú v `navigator.ini` v sekcii `[plugin_snake]` (`speed`, `walls`).
