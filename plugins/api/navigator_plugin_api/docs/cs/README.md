# Klient API

![Požadavek v klientu API: metoda a URL, prostředí, stránky požadavku a JSON, který přišel zpět](shots/api-request.svg)

Klient API odesílá požadavky HTTP a ukazuje, co se vrátí, stejně jako Postman a Bruno. Požadavky uchovává tak jako
Bruno: **kolekce** je složka se souborem `bruno.json` a každý požadavek je v ní textový soubor `.bru`, takže kolekci
lze procházet v panelu, držet v gitu a otevřít i v Bruno.

`Enter` na souboru `.bru` otevře požadavek v jeho okně. Zbytek je v *Nástroje > Zásuvné moduly > Klient API*:

| Položka | Co dělá |
|---|---|
| *Nový požadavek...* | Požadavek v adresáři panelu, pojmenovaný v okně. Adresář, který není v žádné kolekci, se kolekcí stane |
| *Importovat cURL...* | Vložený příkaz `curl`, otevřený jako nový požadavek |
| *Importovat Postman...* | Kolekce Postmanu (v2.1) převedená na kolekci v nové složce adresáře panelu |
| *Importovat OpenAPI...* | Dokument OpenAPI 3 (JSON nebo YAML) převedený na kolekci: požadavek pro každou operaci, složka pro každý tag, prostředí pro každý server |
| *Prostředí...* | Prostředí kolekce, ve které je panel |
| *Historie...* | Co bylo odesláno, nejnovější první |

## Okno požadavku

Horní řádek obsahuje metodu, URL a *Odeslat*; řádek pod ním **prostředí**, ze kterého se doplňují `{{variables}}`
požadavku. Pod nimi jsou stránky požadavku:

- *Parametry*: dotaz. Řídí se URL a URL se řídí jím.
- *Hlavičky*: vlastní hlavičky požadavku. Hlavičky jeho složek a kolekce (`folder.bru`, `collection.bru`) se přidají
  při odeslání, přičemž vlastní hlavičky požadavku mají přednost.
- *Tělo*: jeho druh – žádné, JSON, text, XML, formulář kódovaný v URL nebo formulář multipart – a jeho text v editoru,
  nebo jeho pole. Pole formuláře multipart s hodnotou `@file(path)` odešle ten soubor.
- *Ověření*: žádné, *inherit* (to složky nebo kolekce), Basic, Bearer, klíč API v hlavičce nebo v dotazu, nebo
  klientské přihlašovací údaje OAuth2, jejichž token se získá jednou a uchová, dokud nevyprší.
- *Proměnné*: vlastní proměnné požadavku.

Na stránce s řádky `Ins` jeden přidá, `Enter` ho upraví, `Del` ho smaže a `Space` ho přepíná mezi odesílaným a
uchovaným, ale neodesílaným, stejně jako tlačítka vedle seznamu.

Pod stránkami je to, co se vrátilo: stav, doba trvání a velikost, pak tělo – JSON odsazený a obarvený, Markdown a
HTML zobrazené tak, jak je zobrazuje `F3` – a hlavičky. Proměnná, kterou nic nenastavuje, je uvedena vedle prostředí
a odešle se tak, jak je zapsána.

| Klávesa | Co dělá |
|---|---|
| `Ctrl+Enter` | Odešle požadavek. *Požadavek > Zastavit* ho zastaví |
| `F2` | Uloží požadavek do jeho souboru `.bru`. Nikdy neuložený požadavek se zeptá na název |
| `F3` | Tělo odpovědi v okně prohlížeče |
| `Shift+F3` | Tělo JSON jako datový strom `F3` |
| `Shift+F2` | Uloží tělo odpovědi do souboru |

*Požadavek > Kopírovat jako cURL* vloží požadavek do schránky jako příkaz `curl`, s doplněnými proměnnými a přidaným
ověřením. Uložení zachová i to, co okno neukazuje: kolekce vytvořená v Bruno si ponechá své skripty a testy, které
klient API nespouští.

## Proměnné a prostředí

`{{name}}` v URL, hlavičce, poli nebo těle se při odeslání požadavku doplní z prvního z těchto míst, které ji
nastavuje: vlastní proměnné požadavku, proměnné jeho složek (nejbližší první), zvolené prostředí a nakonec vlastní
proměnné kolekce. `{{process.env.NAME}}` čte soubor `.env` vedle `bruno.json`, potom vlastní prostředí Navigatoru.

*Prostředí...* vypíše prostředí kolekce (`environments/NAME.bru`) a proměnné každého z nich. Proměnná označená jako
*Tajné* uchovává svou hodnotu v klíčence pracovního prostředí, nikdy v souboru: soubor ji jen pojmenuje, takže kolekci
lze sdílet bez jejích hesel a tokenů. Bez klíčenky zapište hodnotu tajné proměnné do souboru `.env` pod stejným
názvem.

## Historie

Každý odeslaný požadavek se uchová spolu s tím, co se vrátilo. *Historie...* je vypíše; filtr ponechá řádky, které
obsahují to, co je do něj napsáno. `Enter` otevře požadavek tak, jak byl odeslán, neuložený a se zobrazenou
odpovědí; `F3` zobrazí odpověď; `Del` záznam smaže. *Vymazat historii* na stránce *Spuštění* ve *Volby > Nastavení*
ji vyprázdní při každém spuštění, stejně jako vlastní historie Navigatoru.

## V panelech

Sloupec *Metoda*, zaškrtnutý v *Nastavení sloupců*, ukazuje metodu každého požadavku vedle jeho názvu. Klepnutí
pravým tlačítkem na soubor `.bru` nabídne *Otevřít v klientu API* a *Kopírovat jako cURL*, požadavek tak, jak je
zapsán.

## Nastavení

*Volby > Nastavení > Klient API* obsahuje časový limit, zda sledovat přesměrování a ověřovat certifikáty, největší
čtené tělo odpovědi, kolik požadavků historie uchovává a zda `Enter` na souboru `.bru` otevře soubor zde. Zásuvný
modul potřebuje `httpx`; bez něj se nic neodešle a okno požadavku řekne, co nainstalovat.
