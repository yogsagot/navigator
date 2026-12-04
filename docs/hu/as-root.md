# Munka rootként

Ha egy lépést a lemezen azért utasítanak el, mert nincs hozzá jogosultsága, a Navigator rootként újra elvégezheti. A
jelszavát a `sudo` révén kéri be, vagy a `pkexec`-re bízza a kérdést. A jelszót nem tárolja, de a root-hozzáférés az
utolsó lépése után néhány percig nyitva marad, és a Navigator kilépésekor bezárul.

## A Rootként kérdés

Ha a másolást, az áthelyezést, a törlést, az átnevezést, egy könyvtár vagy hivatkozás létrehozását, az attribútumok
módosítását, a mentést a szerkesztőben vagy egy fájl olvasását elutasítják, az üzenet felkínálja a *Rootként*
lehetőséget: a *Kihagyás* és a *Mégse* mellett, ha további fájlokkal lehet folytatni, mint a másolásnál vagy a
törlésnél, egyébként csak a *Mégse* mellett. Válassza ezt, adja meg a jelszavát, és a lépés rootként újra lefut -- és
ugyanígy ugyanannak a műveletnek minden későbbi lépése is, újabb kérdés nélkül.

Egy olyan könyvtárba való belépés, amelyet nem olvashat, ugyanezt kérdezi. Ha megválaszolja, a panel rootként
listázza a könyvtárat: útja `root:///path` alakban látszik, és a másolás, a törlés, a megtekintés, a szerkesztés és
a többi ott is ugyanúgy működik, mint bárhol máshol. Azok a parancsok, amelyek Önként és nem rootként futnának, például
a *Panelbe* és a *Merev hivatkozások mutatása*, ott szürkék. Ha felfelé egy olyan könyvtárba lép, amelyet olvashat, a
panel visszatér a lemezre.

## Root-hozzáférés

Az *Eszközök > Root-hozzáférés nyitása* egyszer kéri be a jelszót, és nyitva tartja a root-hozzáférést: amíg be nem
zárják, egy nem olvasható könyvtár kérdés nélkül rootként nyílik meg, a [konzol](console.md) pedig a panelt követő
root-héjat futtat. Amíg nyitva van, a menüsoron az óra mellett *ROOT* látható, illetve a billentyűsoron, ha a menüsor
rejtett vagy a konzol látszik.

Az *Eszközök > Root-hozzáférés bezárása* -- ugyanaz a menüpont, amely a root-hozzáférés nyitva tartása alatt más nevet
kap -- vagy egy kattintás a *ROOT* feliratra bezárja: a rootként böngésző panelek visszatérnek a lemezre, a konzol
pedig vissza az Ön saját héjához.

A root-hozzáférés magától is bezárul, ha egy ideig nem használják, és mindig, amikor a Navigator kilép.

## Beállítások

A beállítások [Rendszer](settings.md#rendszer) oldalán:

- A *Root-jog* választja ki, hogyan legyen root: az *Auto* a `sudo` programot használja, különben a `pkexec`
  programot; a *sudo* és a *pkexec* az adott programot használja; a *Soha ne ajánlja* kikapcsolja. A *Soha ne
  ajánlja* beállítással, vagy ha egyik program sincs telepítve, semmi sem kínálja fel a *Rootként* lehetőséget.
- A *Root nyitva marad tétlenül* azt adja meg, hány percig marad nyitva a root-hozzáférés az utolsó lépése után. `0`
  esetén minden művelet végén azonnal bezárul.

Ha a Navigator már rootként fut, semmit sem kínál fel: minden lépés a rooté.
