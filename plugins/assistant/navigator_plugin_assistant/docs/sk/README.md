# Asistent

Zásuvný modul assistant žiada Claude, model umelej inteligencie spoločnosti Anthropic, aby vysvetľoval súbory, napísal
príkaz shellu pre to, čo opíšete, a písal správy commitov. Niečo odošle, len keď vyberiete jeden z jeho príkazov, a
pred prvou požiadavkou relácie povie, čo odošle.

Potrebujete kľúč API od Anthropic z Claude Console (`console.anthropic.com`). Nastavte ho v
`Možnosti > Nastavenia > Asistent` položkou *Kľúč API...* alebo v premennej prostredia `ANTHROPIC_API_KEY`. Ak je
nástroj príkazového riadka od Anthropic prihlásený (`ant auth login`), použije sa ten, keď nie je nastavený žiadny
kľúč. Požiadavky sa účtujú na účet, ku ktorému kľúč patrí.

## Príkazy

| Príkaz | Kde | Čo robí |
|---|---|---|
| *Vysvetliť tento súbor* | `Nástroje > Zásuvné moduly > Asistent`, kontextová ponuka súboru (v časti *Zásuvné moduly*) | Odošle súbor pod kurzorom a otvorí vysvetlenie od Claude v prehliadači: čo je to za súbor, ako je zostavený, čo je na ňom nápadné |
| *Zhrnúť tento súbor* | Tamže | Podstata súboru v niekoľkých vetách a jeho hlavné body |
| *Príkaz z popisu...* | `Nástroje > Zásuvné moduly > Asistent` | Opýta sa, čo má príkaz robiť, a príkaz, ktorý Claude napíše, vloží do príkazového riadka s poznámkou, čo robí. **Nespustí sa**: prečítajte si ho, podľa potreby ho zmeňte a `Enter` stlačte sami |
| *Navrhnúť správu (Asistent)...* | Okno Commit zásuvného modulu git, ponuka `Git` | Odošle to, čo je pripravené (`git diff --cached`), a správu, ktorú Claude napíše, vloží do riadka správy. Pred commitom ju upravte |

Odpovede na *Vysvetliť* a *Zhrnúť* sú stránky Markdown uložené v adresári vyrovnávacej pamäte Navigatora, takže ich
môžete znova otvoriť z `História zobrazení súborov`.

## Čo sa odosiela

- *Vysvetliť* a *Zhrnúť*: názov súboru a jeho text. Pri súbore väčšom, ako je limit v nastaveniach (na začiatku
  256 KiB), sa opýta: môžete odoslať jeho prvú časť alebo nič. Binárne súbory sa neodosielajú.
- *Príkaz z popisu*: čo ste napísali, cesta k adresáru aktívneho panela, názov vášho shellu a vášho operačného
  systému. Žiadne názvy súborov ani obsah súborov.
- *Navrhnúť správu*: pripravené zmeny, až do toho istého limitu.

Prvá požiadavka každej relácie Navigatora sa pred odoslaním opýta a uvedie, čo sa odosiela, a model. Nič sa
neodosiela pri spustení Navigatora, pri výpise adresára ani pri zobrazení súboru.

Keď model odmietne odpovedať, dozviete sa to. Pri Opus a Sonnet nesie požiadavka záložné riešenie Anthropic na strane
servera: ak jeden model odmietne z bezpečnostných dôvodov, namiesto neho v rámci tej istej požiadavky odpovie iný,
ktorý vyberie Anthropic.

## Nastavenia

`Možnosti > Nastavenia > Asistent`:

| Nastavenie | Čo robí |
|---|---|
| *Model* | Claude Opus 5.5 (najschopnejší, na začiatku), Sonnet 5.5 (rýchlejší, za polovičnú cenu) alebo Haiku 5.5 (najrýchlejší a najlacnejší) |
| *Úsilie* | Koľko model premýšľa, kým odpovie. Na začiatku *Stredné*; *Vysoké* je pomalšie a stojí viac, *Nízke* je rýchlejšie |
| *Limit odoslania súboru* | Limit v KiB, nad ktorým sa na súbor pýta |
| *Pýtať sa pred prvou požiadavkou relácie* | Vypnuté: nepýta sa nič, iba ak je súbor príliš veľký |
| *Kľúč API...* | Nastaví kľúč, uložený v kľúčenke pracovnej plochy, keď je zaškrtnuté *Uložiť do kľúčenky*, inak v `navigator.ini` ako obyčajný text. Prázdny kľúč ho odstráni. Riadok vedľa hovorí, odkiaľ pochádza používaný kľúč |
