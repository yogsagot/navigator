# Prehrávač

Zásuvný modul player prehráva hudbu na pozadí, kým pracujete: vyberte v paneli skladby alebo celé adresáre a pustite
ich, a malé okno ukáže front. Používa [mpv](https://mpv.io), ktorý musí byť nainštalovaný (balík `mpv`); bez neho sú
príkazy sivé a povedia prečo.

## Prehrávanie

`Nástroje > Zásuvné moduly > Fronta prehrávania` alebo kontextová ponuka (pod *Zásuvné moduly*) zvukového súboru alebo
adresára:

| Príkaz | Čo robí |
|---|---|
| *Prehrať vybrané* | Hneď prehrá vybrané súbory (alebo ten pod kurzorom) namiesto toho, čo bolo vo fronte |
| *Pridať do frontu* | Pridá ich za to, čo je vo fronte; ak nič nehrá, prehrá ich |
| *Zobraziť prehrávač* | Otvorí okno frontu |
| *Zastaviť* | Zastaví prehrávanie a vyprázdni front |

Adresár sa prehrá celý, so všetkým, čo obsahuje. Zoznamy skladieb (`.m3u`, `.pls`, `.cue`) sa prehrajú tak, ako sú
zostavené.

## Okno Prehrávač

Okno ukazuje, čo hrá, ako ďaleko je, hlasitosť a front (`▶` označuje práve hranú skladbu). Keď ho zavriete, hudba hrá
ďalej; *Zobraziť prehrávač* ho znova otvorí. Jeho klávesy:

| Kláves | Čo robí |
|---|---|
| `Space` | Pozastaví, alebo znova prehrá |
| `Enter` | Prehrá skladbu pod kurzorom |
| `Ctrl+Right` / `Ctrl+Left` | Ďalšia / predchádzajúca skladba |
| `Right` / `Left` | Posun dopredu / dozadu (o 5 sekúnd) |
| `Gray +` / `Gray -` | Hlasitosť nahor / nadol |
| `Ins` | Pridá výber z panela do frontu |
| `Del` | Odstráni skladbu pod kurzorom z frontu |

To isté je v ponuke okna *Prehrávač* a dá sa to premapovať v `Možnosti > Konfigurácia > Klávesové skratky`.

## Keď sa Navigator ukončí

Hudba sa zastaví. S vypnutým `stop_on_exit` hrá ďalej a ďalší Navigator prevezme ten istý front.

## Nastavenia

V `navigator.ini` pod `[plugin_player]`:

| Nastavenie | Čo robí |
|---|---|
| `enter_plays` | `Enter` na zvukovom súbore ho prehrá namiesto toho, čo hovorí `extensions.ini` (na začiatku vypnuté) |
| `stop_on_exit` | Hudba sa zastaví, keď sa Navigator ukončí (na začiatku zapnuté) |
| `mpv_options` | S čím sa mpv spúšťa (na začiatku `--no-video`: len zvuk) |
| `seek_seconds` | O koľko sa posúvajú `Left` a `Right` (5) |
