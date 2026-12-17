# Asistent

Zásuvný modul assistant žádá Claude, model umělé inteligence společnosti Anthropic, aby vysvětloval soubory, napsal
příkaz shellu pro to, co popíšete, a psal zprávy commitů. Něco odešle jen tehdy, když zvolíte některý z jeho příkazů, a
před prvním dotazem relace řekne, co odesílá.

Potřebujete klíč API od Anthropicu z Claude Console (`console.anthropic.com`). Nastavte jej v
`Volby > Nastavení > Asistent` položkou *Klíč API...*, nebo v proměnné prostředí `ANTHROPIC_API_KEY`. Je-li přihlášen
nástroj příkazového řádku Anthropicu (`ant auth login`), použije se, když není nastaven žádný klíč. Dotazy se účtují na
účet, kterému klíč patří.

## Příkazy

| Příkaz | Kde | Co dělá |
|---|---|---|
| *Vysvětlit tento soubor* | `Nástroje > Zásuvné moduly > Asistent`, místní nabídka souboru (pod *Zásuvné moduly*) | Odešle soubor pod kurzorem a otevře Claudovo vysvětlení v prohlížeči: co je to za soubor, jak je sestaven, co je na něm nápadné |
| *Shrnout tento soubor* | Totéž | Podstata souboru v několika větách a jeho hlavní body |
| *Příkaz z popisu...* | `Nástroje > Zásuvné moduly > Asistent` | Zeptá se, co má příkaz dělat, a vloží příkaz, který Claude napíše, na příkazový řádek s poznámkou, co dělá. **Nespustí se**: přečtěte si jej, podle potřeby jej upravte a stiskněte `Enter` sami |
| *Navrhnout zprávu (Asistent)...* | Okno Commit zásuvného modulu git, nabídka `Git` | Odešle to, co je připraveno (`git diff --cached`), a vloží zprávu, kterou Claude napíše, do řádku zprávy. Před commitem ji upravte |

Odpovědi na *Vysvětlit* a *Shrnout* jsou stránky Markdownu uložené v adresáři mezipaměti Navigatoru, takže je můžete
znovu otevřít z `Historie zobrazení`.

## Co se odesílá

- *Vysvětlit* a *Shrnout*: název souboru a jeho text. U souboru většího než limit v nastavení (zpočátku 256 KiB) se
  Navigator zeptá: můžete odeslat jeho první část, nebo nic. Binární soubory se neodesílají.
- *Příkaz z popisu*: co jste napsali, cesta k adresáři aktivního panelu, název vašeho shellu a operačního systému.
  Žádné názvy souborů a žádný obsah souborů.
- *Navrhnout zprávu*: připravené změny, až do stejného limitu.

První dotaz každé relace Navigatoru se před odesláním zeptá a uvede, co se odesílá a jakému modelu. Nic se neodesílá
při spuštění Navigatoru, při výpisu adresáře ani při prohlížení souboru.

Když model odmítne odpovědět, dozvíte se to. U modelů Opus a Sonnet nese dotaz záložní řešení na straně serveru
Anthropicu: odmítne-li jeden model z bezpečnostních důvodů, odpoví místo něj jiný, kterého vybere Anthropic, v rámci
téhož dotazu.

## Nastavení

`Volby > Nastavení > Asistent`:

| Nastavení | Co dělá |
|---|---|
| *Model* | Claude Opus 5.5 (nejschopnější, zpočátku), Sonnet 5.5 (rychlejší, za poloviční cenu) nebo Haiku 5.5 (nejrychlejší a nejlevnější) |
| *Úsilí* | Jak moc model přemýšlí, než odpoví. Zpočátku *Střední*; *Vysoké* je pomalejší a stojí víc, *Nízké* je rychlejší |
| *Limit odeslání souboru* | Limit v KiB, nad kterým se Navigator na soubor zeptá |
| *Ptát se před prvním dotazem relace* | Je-li vypnuto, nic se neptá, pokud soubor není příliš velký |
| *Klíč API...* | Nastaví klíč, uložený v klíčence pracovního prostředí, je-li zaškrtnuto *Uložit do klíčenky*, jinak v `navigator.ini` jako prostý text. Prázdný klíč jej odstraní. Řádek vedle něj říká, odkud pochází používaný klíč |
