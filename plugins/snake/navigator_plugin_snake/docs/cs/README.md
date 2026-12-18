# Had

Veďte hada po poli k jeho potravě. Každé sousto ho prodlouží o jeden článek a přinese body; náraz do zdi nebo do sebe
sama hru ukončí. Zvolte `≡ > Hry > Had`.

## Hraní

Hra čeká na první šipku. Pak had pokračuje směrem, kterým byl naposledy otočen:

| Klávesa | Co dělá |
|---|---|
| Šipky | Zatáčejí. Dvě rychlé zatáčky se zachovají obě, takže projde i těsná otočka do protisměru; otočení přímo zpět se ignoruje |
| `Space`, `F3` | Pauza, nebo pokračování (pokračuje i šipka) |
| `F2` | Nová hra |
| `F4` | Nejlepší výsledky |
| `F5` | Volby |
| `Esc` | Zavře okno |

Hra se sama pozastaví, kdykoli přepnete do jiného okna. Nad polem se ukazuje skóre, délka hada, rychlost a dosavadní
rekord. Zaplníte-li celé pole, vyhráli jste.

## Bodování

Sousto má hodnotu rychlosti (1 až 9), se zdmi dvojnásobnou: rychlejší a těžší hry dávají víc bodů.

## Nejlepší výsledky

Uchovává se deset nejlepších her, zvlášť se zdmi a bez nich. Hra dost dobrá na to, aby se dostala do seznamu, se zeptá
na vaše jméno.

## Volby

| Volba | Co dělá |
|---|---|
| Rychlost | 1 (nejpomaleji) až 9 |
| Zdi | Se zdmi, okraj pole ukončí hru. Žádné, had vyleze na druhé straně (za poloviční body) |

OK začne novou hru. Obojí se ukládá v `navigator.ini` v sekci `[plugin_snake]` (`speed`, `walls`).
