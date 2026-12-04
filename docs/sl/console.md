# Ukazna vrstica in konzola

Pod ploščami je ukazna vrstica, za okni pa konzola: terminal, v katerem deluje vaša lupina.

## Ukazna vrstica

Vse, kar vtipkate, ko ima tipkovnico plošča, gre v ukazno vrstico. `Enter` jo zažene v lupini, v mapi aktivne
plošče, izpis pa se pokaže v konzoli.

![Ukazna vrstica z vtipkanim 'cat s' in seznamom obeh imen, ki ga dopolnjujeta](shots/completion.svg)

| Tipka | Kaj naredi |
|---|---|
| `Enter` | Zažene ukaz |
| `Ctrl+Enter` | Vstavi v vrstico ime datoteke pod kazalcem |
| `Ctrl+E`, `Ctrl+X` | Prikliče prejšnji in naslednji ukaz |
| `Tab` | Dopolni besedo, ki jo tipkate, kadar ima vrstica besedilo |
| `Esc` | Počisti vrstico |

Dokler ima vrstica besedilo, jo urejajo `Left`, `Right`, `Home` in `End`. `Enter` na programu v plošči ga zažene.

Po ukazu plošči znova prebereta svoji mapi, aktivna plošča pa sledi lupini, če je ukaz zamenjal mapo.

## Konzola

`Ctrl+O` skrije okna in pokaže konzolo; ponovni `Ctrl+O` jih vrne. Dokler so okna skrita, tipke gredo lupini ali
programu, ki v njej teče.

![Konzola: dva ukaza, vtipkana ob pozivu lupine, ls -l in git status --short, z izpisom, spodaj pa ukazna vrstica](shots/console.svg)

`Shift+PgUp` in `Shift+PgDn` se pomikata nazaj po tem, kar je konzola prikazala, `Shift+Up` in `Shift+Down` pa se
pomikata po eno vrstico.

Dokler v konzoli teče program, dobi vsako tipko, tudi `F1` in `F10`; program najprej zapustite na njegov način.

## Ukaz v oknu

Ukaz lahko teče v lastnem oknu ob ploščah, ne v konzoli. Ukazno vrstico začnite z `&` ali pritisnite `Shift+Enter`
namesto `Enter`.

![Oddaljena lupina v oknu z naslovom ssh backup@files.example.org: pozdrav strežnika in ukaz df z izpisom](shots/command-window.svg)

Program v oknu dobi vse tipke razen tistih, ki prinesejo drugo okno naprej. Ko se konča, okno obdrži izpis, njegov
naslov pa pove, kako se je končal; `Esc` ali `Enter` ga zapre. Če okno zaprete, medtem ko program teče, se program
konča.

*Orodja > Oddaljena lupina* v takem oknu odpre lupino na strežniku, v vsebniku ali na napravi.

## Izvedi ukaz

*Datoteka > Izvedi ukaz OS* vpraša po ukazu v vrstici, ki si deli zgodovino z ukazno vrstico.

- *V oknu* ga zažene v lastnem oknu, ne v konzoli.
- *Povečano* odpre to okno čez celotno namizje.
- *Modalno* zadrži tipkovnico v tem oknu, dokler se ne zapre.

## Zgodovina ukazov

`Alt+F8` ali *Orodja > Zgodovina ukazov* našteje ukaze, ki ste jih vtipkali, najnovejši je zadnji.

![Okno Zgodovina ukazov: šest ukazov, prvi označen kot ohranjen, in gumbi Zaženi, Vstavi, Uredi, Ubij in Prekliči](shots/command-history.svg)

- *Zaženi* ali `Enter` zažene ukaz pod kazalcem.
- *Vstavi* ga postavi v ukazno vrstico, ne da bi ga zagnal.
- *Uredi* ga spremeni v oknu; spremenjeni ukaz postane najnovejši.
- *Ubij* ali `Del` ga odstrani iz zgodovine.

Tipkanje na seznamu gre v vrstico *Filter* nad njim, seznam pa pokaže samo ukaze, ki vsebujejo besedilo, ne glede
na velikost črk; `Esc` jo počisti, kakor tudi *X* ob njej.

*Orodja > Mehko iskanje zgodovine*, `Alt+Shift+F8`, išče po ukazih, vtipkanih tukaj in v lupini, s programom `fzf`.

## Zgodovine datotek

`Alt+PgDn` našteje prej ogledane datoteke, `Alt+PgUp` pa prej urejane datoteke; v meniju *Orodja* sta to
*Zgodovina ogledov datotek* in *Zgodovina urejanja datotek*. *Odpri* ponovno odpre datoteko pod kazalcem, *Izbriši
zapis* pa jo odstrani s seznama.
