# Hakemistopuut

Puu näyttää hakemistot niin, että niiden sisällä olevat hakemistot on sisennetty alle.

| Näppäin | Mitä se tekee |
|---|---|
| `Up`, `Down` | Siirtävät kohdistinta |
| `Right` | Avaa hakemiston ja siirtyy siihen |
| `Left` | Siirtyy hakemistoon, jossa se on |
| `+`, `-` tai `Space` | Avaa tai sulkee hakemiston |
| `*` | Avaa jokaisen hakemiston |
| `Enter` | Valitsee hakemiston |
| `Ctrl+S` | Haku: kirjoita nimen alku; `/` jatkaa löytyneen hakemiston sisällä |

Puu näyttää piilohakemistot, kun paneeli näyttää ne (`Ctrl+H`).

## Paneelin vieressä oleva puu

`Ctrl+T` tuo puun sen paneelin paikalle, joka ei ole aktiivinen. Se seuraa aktiivista paneelia, ja paneeli seuraa sitä: kun kohdistin pysähtyy puun hakemistoon, paneeli näyttää kyseisen hakemiston. Jos asetusten sivulla [Tiedostopaneelit](settings.md#tiedostopaneelit) valinta *Automaattinen hakemiston vaihto* ei ole valittuna, vain `Enter` tekee niin.

![Hakemistopuu paneelin paikalla, hakemiston polku ja sen alla tiedostojen lukumäärä](shots/tree-panel.svg)

## Hakemiston vaihto

`Alt+T` avaa puun valintaikkunaan, josta valitaan aktiivisen paneelin hakemisto. *Uusi hak.* luo hakemiston kohdistimen kohdalle, ja *Virkistä* lukee puun uudelleen.

![Valitse hakemisto -ikkuna: puu vasemmalla, kohdistin hakemistossa src, ja sen painikkeet oikealla](shots/change-directory.svg)

## Puuikkuna

![Hakemistopuu-ikkuna: projektin hakemistot, src avattuna ja kohdistimen kohdalla, sekä sen tiedostojen määrä ja koko alareunassa](shots/tree-window.svg)

*Levy > Hakemistopuu* avaa puun omaan ikkunaansa työpöydälle, ja se pysyy auki, kun työskentelet muualla. `Enter` hakemistossa lähettää aktiivisen tiedostonhallinnan aktiivisen paneelin sinne. Ikkunalla on oma valikkonsa *Puu*, jossa on *Virkistä* (`Ctrl+R`), *Pikahaku* (`Ctrl+S`) ja *Sulje*; myös `Esc` sulkee sen.
