# Möpputré

Tré sýnir möppur með möppunum inni í þeim inndregnum fyrir neðan.

| Lykill | Hvað hann gerir |
|---|---|
| `Up`, `Down` | Færa bendilinn |
| `Right` | Opna möppuna og fara inn í hana |
| `Left` | Fara í möppuna sem hún er í |
| `+`, `-` eða `Space` | Opna eða loka möppunni |
| `*` | Opna hverja möppu |
| `Enter` | Velja möppuna |
| `Ctrl+S` | Leit: skrifaðu upphaf nafns; `/` heldur áfram inni í möppunni sem fannst |

Tré sýnir faldar möppur þegar spjaldið gerir það (`Ctrl+H`).

## Tréð við hlið spjalds

`Ctrl+T` setur tré í stað spjaldsins sem er ekki virkt. Það fylgir virka spjaldinu og spjaldið fylgir því: að hvíla
bendilinn á möppu í trénu sýnir þá möppu í spjaldinu. Ef *Sjálfvirk möppuskipti* er ekki hakað á síðunni
[Skráaspjöld](settings.md#skráaspjöld) í stillingunum gerir aðeins `Enter` það.

![Möpputréð í stað spjalds, með slóð möppunnar og fjölda skráa undir henni](shots/tree-panel.svg)

## Skipta um möppu

`Alt+T` opnar tré í glugga til að velja möppu virka spjaldsins. *MkDir* býr til möppu undir bendlinum og
*Endurlesa* les tréð aftur.

![Glugginn Velja möppu: tréð til vinstri með bendilinn á src, og hnappar þess til hægri](shots/change-directory.svg)

## Trégluggi

![Glugginn Möpputré: möppur verkefnisins, src opin og undir bendlinum, og fjöldi skráa í henni og stærð þeirra neðst](shots/tree-window.svg)

*Diskur > Möpputré* opnar tréð í sérstökum glugga á skjáborðinu, sem helst opinn meðan þú vinnur annars staðar.
`Enter` á möppu sendir virka spjald virka skráastjórans þangað. Glugginn hefur sína eigin valmynd, *Tré*, með
*Endurlesa* (`Ctrl+R`), *Hraðleit* (`Ctrl+S`) og *Loka*; `Esc` lokar honum líka.
