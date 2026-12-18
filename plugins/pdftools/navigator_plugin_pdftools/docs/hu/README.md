# PDF-eszközök

A PDF-eszközök a panelen kiválasztott PDF-fájlokon dolgoznak: a jelölteken, vagy a kurzor alatt lévőn. Az
`Eszközök > Bővítmények > PDF-eszközök` menüben találhatók; az *Oldalak forgatása* és az *Oldalak kinyerése* egy PDF
jobb gombos menüjében is megvan (a *Bővítmények* alatt).

Minden új fájl az eredeti mellé kerül, ugyanabba a könyvtárba, és meglévő fájl soha nem íródik felül: a foglalt név
számot kap, mint a `merged (2).pdf`. Az egyetlen kivétel az *Oldalak forgatása*, ha be van kapcsolva
*Az eredeti cseréje*. Egy fájl vagy egészében íródik ki, vagy egyáltalán nem, a hosszú művelet pedig mutatja az
előrehaladását, és leállítható.

## Egyesítés

Az `Egyesítés...` a kiválasztott PDF-ek (kettő vagy több) oldalait egymás után egy új fájlba teszi. Az ablak abban a
sorrendben sorolja fel őket, ahogy az oldalaik következni fognak: egy fájlt a *Feljebb* és a *Lejjebb* gombbal
mozgathat, és nevet adhat az új fájlnak (kezdetben `merged.pdf`).

## Szétvágás oldalakra

Minden kiválasztott PDF minden oldala külön fájl lesz: a `report.pdf`-ből `report-001.pdf`, `report-002.pdf` és így
tovább lesz.

## Oldalak kinyerése

Megkérdezi, mely oldalakat, majd a megadott sorrendben egy róluk elnevezett új fájlba írja őket: `report-p1-3,5.pdf`.
Az oldalakat úgy kell megadni, mint egy nyomtatási párbeszédablakban: `1-3, 5, 8-` az 1-től 3-ig terjedő oldalakat,
az 5. oldalt és a 8. oldaltól a végéig tartó részt jelenti; a `3,1` a 3. oldalt az 1. oldal elé teszi.

## Oldalak forgatása

Megkérdezi, mely oldalakat (kezdetben mindet) és merre: 90 fok az óramutató irányába, 180 fok, vagy 90 fok az
óramutatóval ellentétesen. Az eredmény a `report-rotated.pdf`-be kerül, vagy *Az eredeti cseréje* esetén magára a
fájlra.

## Titkosítás és visszafejtés

A `Titkosítás...` kétszer kér jelszót, és megírja a `report-encrypted.pdf`-et, amely megnyitáskor ezt a jelszót kéri.
AES-256-ot használ, ha a `cryptography` Python-csomag telepítve van; nélküle a gyengébb RC4-et használja, és erről
értesítést kap.

A `Visszafejtés...` bekéri a kiválasztott titkosított PDF-ek jelszavát, és jelszó nélkül megírja a
`report-decrypted.pdf`-et.

Jelszót igénylő PDF-et nem lehet egyesíteni, szétvágni, oldalakat kinyerni belőle vagy forgatni: előbb fejtse vissza.
