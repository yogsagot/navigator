# Práce s PDF

Nástroje pro práci s PDF pracují se soubory PDF vybranými v panelu: s označenými, nebo s tím pod kurzorem. Najdete je v `Nástroje > Zásuvné moduly > Práce s PDF`; *Otočit stránky* a *Vyjmout stránky* jsou také v místní nabídce souboru PDF (pravé tlačítko myši, pod *Zásuvné moduly*).

Každý nový soubor vznikne vedle originálu, ve stejném adresáři, a existující soubor se nikdy nepřepíše: k obsazenému názvu se přidá číslo, jako v `merged (2).pdf`. Jedinou výjimkou je *Otočit stránky* s volbou *Nahradit originál*. Soubor se zapíše celý, nebo vůbec, a dlouhá operace ukazuje svůj průběh a lze ji zastavit.

## Sloučit

`Sloučit...` vloží stránky vybraných PDF (dvou či více) jednu za druhou do nového souboru. Okno je vypíše v pořadí, v jakém budou jejich stránky následovat: soubor přesunete tlačítky *Nahoru* a *Dolů*; novému souboru dejte název (zpočátku `merged.pdf`).

## Rozdělit na stránky

Z každé stránky každého vybraného PDF se stane samostatný soubor: z `report.pdf` vzniknou `report-001.pdf`, `report-002.pdf` a tak dále.

## Vyjmout stránky

Zeptá se, které stránky, a pak je v zadaném pořadí zapíše do nového souboru pojmenovaného podle nich: `report-p1-3,5.pdf`. Stránky se zadávají jako v dialogu tisku: `1-3, 5, 8-` jsou stránky 1 až 3, stránka 5 a stránky od 8 do konce; `3,1` dá stránku 3 před stránku 1.

## Otočit stránky

Zeptá se, které stránky (zpočátku všechny) a kterým směrem: o 90 stupňů doprava, o 180 stupňů, nebo o 90 stupňů doleva. Výsledek se zapíše do `report-rotated.pdf`, nebo s volbou *Nahradit originál* přímo přes soubor samotný.

## Zašifrovat a dešifrovat

`Zašifrovat...` se dvakrát zeptá na heslo a zapíše `report-encrypted.pdf`, který si toto heslo při otevření vyžádá. Je-li nainstalován balíček Pythonu `cryptography`, použije AES-256; bez něj se použije slabší RC4 a budete na to upozorněni.

`Dešifrovat...` se zeptá na heslo vybraných zašifrovaných PDF a zapíše `report-decrypted.pdf` bez hesla.

PDF, které vyžaduje heslo, nelze sloučit, rozdělit, vyjmout z něj stránky ani otočit: nejprve je dešifrujte.
