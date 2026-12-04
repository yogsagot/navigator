# Tipke in barve

## Bližnjice tipkovnice

*Možnosti > Konfiguracija > Bližnjice tipkovnice* spremeni, katera tipka kaj naredi. Tipke so naštete po
razdelkih, po enega za vsako mesto, kjer delujejo: povsod, upravitelj datotek, urejevalnik, pregledovalnik,
pogovorna okna in tako naprej.

![Okno Bližnjice tipkovnice: razdelki na levi, ukazi enega z njihovimi tipkami in gumbi na desni](shots/key-bindings.svg)

Izberite ukaz in pritisnite tipko, ki jo želite zanj.

*Shrani* zapiše celoten nabor v datoteko, *Naloži* pa enega prebere. Navigator ima štiri nabore: privzetega ter
nabore po vzoru WordStar, DOS Navigator 1.51 in Emacs.

Bližnjice so shranjene v `keybindings.ini` v konfiguracijski mapi. Tipke, ki premikajo kazalec po seznamih in
besedilu, so nespremenljive.

## Barve

*Možnosti > Barve* spremeni barve teme, ki je v uporabi.

![Okno Barve: izbrana skupina Datotečna plošča, njeni deli, barvi ospredja in ozadja, atributi in vzorec besedila](shots/colors.svg)

- *Skupina* in *Del* izbereta, kaj pobarvati.
- *Ospredje* in *Ozadje* izbereta med šestnajstimi barvami; vrstici ob njiju sprejmeta poljubno barvo, kot ime
  ali kot `#rrggbb`.
- Pet polj nastavi krepko, zatemnjeno, ležeče, podčrtano in obrnjeno. Polje z `?` pusti atribut, kot ga del
  podeduje.

Zaslon sledi med spreminjanjem. *OK* obdrži spremembe za to temo; *Prekliči* vse vrne.

*Shrani paleto* shrani barve kot vašo lastno temo, ki ju `--theme` in *Naloži paleto* nato najdeta. *Naloži
paleto* prevzame barve druge teme.

Če želite uporabiti drugo temo, zaženite Navigator z `--theme IME`; `--list-themes` našteje teme.
