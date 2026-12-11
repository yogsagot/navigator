# API-kliens

![Egy kérés az API-kliensben: a metódus és az URL, a környezet, a kérés lapjai és a visszakapott JSON](shots/api-request.svg)

Az API-kliens HTTP-kéréseket küld, és megmutatja, mi jön vissza, ahogy a Postman és a Bruno is. A kéréseket úgy
tárolja, ahogy a Bruno: egy **gyűjtemény** egy `bruno.json` fájlt tartalmazó mappa, benne minden kérés egy `.bru`
szövegfájl, így a gyűjtemény panelen böngészhető, gitben tartható, és a Brunóban is megnyitható.

Egy `.bru` fájlon az `Enter` a kérést a saját ablakában nyitja meg. A többit az *Eszközök > Bővítmények > API-kliens*
tartalmazza:

| Menüpont | Mit csinál |
|---|---|
| *Új kérés...* | Egy kérés a panel könyvtárában, egy ablakban megadott névvel. A gyűjteményhez nem tartozó könyvtárból gyűjtemény lesz |
| *cURL importálása...* | Egy beillesztett `curl` parancs, új kérésként megnyitva |
| *Postman importálása...* | Egy Postman-gyűjtemény (v2.1) gyűjteménnyé alakítva, a panel könyvtárának egy új mappájában |
| *OpenAPI importálása...* | Egy OpenAPI 3 dokumentum (JSON vagy YAML) gyűjteménnyé alakítva: minden művelethez egy kérés, minden címkéhez egy mappa, minden szerverhez egy környezet |
| *Környezetek...* | Annak a gyűjteménynek a környezetei, amelyben a panel áll |
| *Előzmények...* | Ami el lett küldve, a legújabb elöl |

## A kérés ablaka

A felső sorban van a metódus, az URL és a *Küldés*; az alatta levőben a **környezet**, amelyből a kérés
`{{variables}}` változói kitöltődnek. Alattuk vannak a kérés lapjai:

- *Paraméterek*: a lekérdezés. Követi az URL-t, és az URL is követi őt.
- *Fejlécek*: a kérés saját fejlécei. A mappáié és a gyűjteményé (`folder.bru`, `collection.bru`) küldéskor
  hozzáadódik, ütközéskor a kérés sajátja nyer.
- *Törzs*: a fajtája -- nincs, JSON, szöveg, XML, URL-kódolt űrlap vagy multipart űrlap -- és a szövege a
  szerkesztőben, vagy a mezői. Az a multipart mező, amelynek értéke `@file(path)`, azt a fájlt küldi el.
- *Hitelesítés*: nincs, *inherit* (a mappáé vagy a gyűjteményé), Basic, Bearer, API-kulcs fejlécben vagy a
  lekérdezésben, illetve OAuth2 kliens-hitelesítő adatok, amelyek tokenjét egyszer kéri le, és lejáratáig megőrzi.
- *Változók*: a kérés saját változói.

Egy sorokból álló lapon az `Ins` új sort ad hozzá, az `Enter` szerkeszti, a `Del` törli, a `Space` pedig átváltja
elküldött és megőrzött, de el nem küldött között, ahogy a lista melletti gombok is.

A lapok alatt látható, mi jött vissza: az állapot, az eltelt idő és a méret, aztán a törzs -- a JSON tagolva és
színezve, a Markdown és a HTML úgy, ahogy az `F3` mutatja -- és a fejlécek. Az a változó, amelyet semmi nem állít be,
a környezet mellett jelenik meg, és úgy küldődik el, ahogy le van írva.

| Billentyű | Mit csinál |
|---|---|
| `Ctrl+Enter` | Elküldi a kérést. A *Kérés > Leállítás* megállítja |
| `F2` | A kérést a `.bru` fájljába menti. A még sosem mentett kérés nevet kér |
| `F3` | A válasz törzse egy nézőablakban |
| `Shift+F3` | Egy JSON-törzs az `F3` adatfájaként |
| `Shift+F2` | A válasz törzsét fájlba menti |

A *Kérés > Másolás cURL-ként* a kérést `curl` parancsként a vágólapra teszi, kitöltött változókkal és hozzáadott
hitelesítéssel. A mentés megtartja azt is, amit az ablak nem mutat: a Brunóban készült gyűjtemény megtartja a
szkriptjeit és tesztjeit, amelyeket az API-kliens nem futtat.

## Változók és környezetek

Az URL-ben, egy fejlécben, egy mezőben vagy a törzsben álló `{{name}}` a kérés küldésekor töltődik ki, az alábbiak
közül az elsőből, amely beállítja: a kérés saját változói, a mappáié (a legközelebbi elöl), a kiválasztott környezet,
végül a gyűjtemény sajátjai. A `{{process.env.NAME}}` a `bruno.json` melletti `.env` fájlt olvassa, aztán a Navigator
saját környezetét.

A *Környezetek...* felsorolja a gyűjtemény környezeteit (`environments/NAME.bru`) és mindegyik változóit. A *Titkos*
jelölésű változó értéke az asztal kulcstartójában marad, sosem a fájlban: a fájl csak megnevezi, így a gyűjtemény
jelszavak és tokenek nélkül megosztható. Kulcstartó nélkül a titok értékét ugyanazon a néven a `.env` fájlba tegye.

## Előzmények

Minden elküldött kérés megmarad azzal együtt, amit visszakapott. Az *Előzmények...* felsorolja őket; a szűrő azokat a
sorokat tartja meg, amelyekben szerepel a beléje gépelt szöveg. Az `Enter` egy kérést úgy nyit meg, ahogy elküldték,
mentetlenül, a válaszával együtt; az `F3` a választ mutatja; a `Del` törli a bejegyzést. Az *Előzmények törlése*, a *Beállítások > Beállítások* *Indulás* lapján, minden induláskor kiüríti, ahogy a Navigator saját előzményeit is.

## A panelekben

A *Metódus* oszlop, ha be van jelölve az *Oszlopok beállítása* ablakban, minden kérés metódusát a neve mellett
mutatja. Egy `.bru` fájlon a jobb kattintás felkínálja a *Megnyitás az API-kliensben* és a *Másolás cURL-ként*
pontot, a kérést úgy, ahogy le van írva.

## Beállítások

A *Beállítások > Beállítások > API-kliens* lapon van az időkorlát, hogy követi-e az átirányításokat és ellenőrzi-e a
tanúsítványokat, a legnagyobb beolvasott választörzs, hogy hány kérést őriznek meg az előzmények, és hogy egy `.bru`
fájlon az `Enter` itt nyissa-e meg. A bővítménynek szüksége van a `httpx` csomagra; nélküle semmi sem küldődik el, és a
kérés ablaka megmondja, mit kell telepíteni.
