# Kataloogipuud

Puu näitab katalooge, kusjuures neis olevad kataloogid on nende all taandega.

| Klahv | Mida ta teeb |
|---|---|
| `Up`, `Down` | Liigutavad kursorit |
| `Right` | Avab kataloogi ja siseneb sellesse |
| `Left` | Läheb kataloogi, milles see asub |
| `+`, `-` või `Space` | Avab või sulgeb kataloogi |
| `*` | Avab kõik kataloogid |
| `Enter` | Valib kataloogi |
| `Ctrl+S` | Otsing: tippige nime algus; `/` jätkab leitud kataloogi sees |

Puu näitab peidetud katalooge siis, kui paneel seda teeb (`Ctrl+H`).

## Paneeli kõrval olev puu

`Ctrl+T` paneb puu selle paneeli asemele, mis pole aktiivne. See järgib aktiivset paneeli ja paneel järgib seda:
kui peatate kursori puus kataloogil, näitab paneel seda kataloogi. Kui seadete lehel
[Failipaneelid](settings.md#failipaneelid) on *Automaatne kataloogi vahetus* märkimata, teeb seda ainult `Enter`.

![Kataloogipuu paneeli asemel, kataloogi tee ja selle all failide arv](shots/tree-panel.svg)

## Kataloogi vahetamine

`Alt+T` avab kastis puu, millest valida aktiivse paneeli kataloog. *Uus kat.* teeb kursori alla kataloogi ja
*Värskenda* loeb puu uuesti.

![Kataloogi valimise kast: vasakul puu kursoriga kataloogil src ja paremal selle nupud](shots/change-directory.svg)

## Puu aken

![Kataloogipuu aken: projekti kataloogid, src avatud ja kursori all, ning allosas selles olevate failide arv ja suurus](shots/tree-window.svg)

*Ketas > Kataloogipuu* avab puu töölaual oma aknas, mis jääb lahti, kui töötate mujal. `Enter` kataloogil saadab
aktiivse failihalduri aktiivse paneeli sinna. Aknal on oma menüü *Puu*, milles on *Loe uuesti* (`Ctrl+R`),
*Kiirotsing* (`Ctrl+S`) ja *Sulge*; ka `Esc` sulgeb selle.

## Kataloogide suurused

*Ketas > Kataloogide suurused* mõõdab aktiivse paneeli kataloogi ja loetleb selle sisu suuruse järgi, et näeksite,
mis ruumi võtab.

![Kataloogide suuruste aken: iga kirje suurus, selle osa ribana ja mitu kirjet selles on, suurimad esimesena](shots/directory-sizes.svg)

| Klahv | Mida ta teeb |
|---|---|
| `Enter`, `Right` | Siseneb kataloogi |
| `Backspace`, `Left` | Läheb tagasi välja |
| `Ctrl+N`, `Ctrl+S`, `Ctrl+E` | Sorteerib nime, suuruse, kirjete arvu järgi; uuesti pöörab ümber |
| `Ctrl+A` | Vahetab sisu suuruse ja kettal võetud ruumi vahel |
| `F8`, `Del` | Kustutab, nagu paneelis |
| `Ctrl+R` | Mõõdab uuesti |
