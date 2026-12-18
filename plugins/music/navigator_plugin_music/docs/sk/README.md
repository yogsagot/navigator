# Hudba

Zásuvný modul music číta tagy vašich skladieb (MP3, FLAC, Ogg, Opus, M4A a ďalších), zobrazuje ich v paneloch,
premenúva podľa nich skladby a upravuje ich.

## V paneloch

Okno *Nastavenie stĺpcov* (`Alt+K`) má pre podrobné zobrazenie *Umelec*, *Album*, *Názov*, *Skladba* (`3/12`) a *Dĺžka*
(`3:45`), na začiatku všetky vypnuté. `Alt+B` (poradie triedenia) obsahuje *podľa albumu a skladby*: podľa umelca
albumu, albumu, disku a skladby, tak ako album hrá.

Skladby sa čítajú len vtedy, keď je zobrazený niektorý z týchto stĺpcov alebo je panel zoradený podľa albumu, takže
adresár, kde ich nepoužívate, nestojí nič.

## Premenovať podľa tagov

Označte skladby a zvoľte `Nástroje > Zásuvné moduly > Hudobné tagy > Premenovať podľa tagov...` (aj v
`Súbor > Nástroje premenovania`). Otvorí sa okno hromadného premenovania (`Alt+A`) s tagmi každej skladby ako poľami
masky názvu, počnúc `[F:track] - [F:title]`: z `track01.mp3` sa stane `01 - Hells Bells.mp3`. Masku si zmeňte podľa
ľubovôle:

| Pole | Čo doplní |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Umelca, umelca albumu |
| `[F:album]`, `[F:title]`, `[F:genre]` | Album, názov skladby, jej žáner |
| `[F:track]`, `[F:disc]` | Číslo skladby na dve číslice (`03`); číslo disku |
| `[F:year]` | Rok |

`/` v tagu (`AC/DC`) sa zmení na `_` a skladba bez tagu nechá to pole prázdne. Všetko, čo okno vie, je k dispozícii:
náhľad každého nového názvu, kontroly aj `Ctrl+Z`.

## Upraviť tagy

`Nástroje > Zásuvné moduly > Hudobné tagy > Upraviť tagy...` alebo *Hudba: upraviť tagy...* v kontextovej ponuke
skladby (pod *Zásuvné moduly*) zobrazí názov, umelca, album, umelca albumu, rok, skladbu, disk a žáner. Keď je
označených viac skladieb, pole ukazuje to, čo majú všetky spoločné, a je prázdne tam, kde sa líšia: zapíšu sa len polia,
ktoré zmeníte, a to do každej označenej skladby. Vyprázdnenie poľa, ktoré mali všetky, ten tag odstráni.

Skladby sa zapisujú vo vlákne, pri mnohých s oknom priebehu. `Súbor > Späť` (`Ctrl+Z`) vráti pôvodné tagy.

Zásuvný modul potrebuje balík Pythonu `mutagen`; bez neho sú príkazy sivé a povedia prečo.
