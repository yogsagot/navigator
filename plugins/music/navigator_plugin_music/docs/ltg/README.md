# Muzika

Muzikys spraudnis nūlosa jiusu dzīsmu birkys -- MP3, FLAC, Ogg, Opus, M4A i cytu --, ruoda jūs paneļūs, puorsauc
dzīsmys piec jom i jūs lobuoj.

## Paneļūs

Lūgs *Kolonu īstateišona* (`Alt+K`) detalizātajam skotam pīduovoj kolonys *Izpildeituojs*, *Albums*, *Nūsaukums*,
*Celiņs* (`3/12`) i *Garums* (`3:45`), suokumā vysys izslāgtys. `Alt+B` (kuortuošona) pīduovoj *piec albuma i celiņa*:
piec albuma izpildeituoja, albuma, diska i celiņa, taidā kuorteibā, kaidā albums skan.

Dzīsmys teik nūlaseitys tik tod, kod redzama kaida nu itūs kolonu voi paneļs ir sakuortuots piec albuma, tod
direktorejā, kur jūs naizmontojat, tys nikuo namaksoj.

## Puorsaukt piec birkom

Atzeimejit dzīsmys i izavielejit `Reiki > Spraudni > Muzikys birkys > Puorsaukt piec birkom...` (tys ir ari
`Fails > Puorsaukšonys reiki`). Tys attaisa grupys puorsaukšonys lūgu (`Alt+A`), kurā kotrys dzīsmys birkys ir vuorda
maskys lauki, suocūt ar `[F:track] - [F:title]`: `track01.mp3` palīk par `01 - Hells Bells.mp3`. Mainit masku, kai
gribit:

| Lauks | Kū tys īlik |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Izpildeituoju, albuma izpildeituoju |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albumu, dzīsmys nūsaukumu, juos žanru |
| `[F:track]`, `[F:disc]` | Celiņa numeru div ciparu plotumā (`03`); diska numeru |
| `[F:year]` | Godu |

`/` birkā (`AC/DC`) palīk par `_`, i dzīsmei bez birkys itys lauks palīk tukšs. Vyss, kū lūgs dora, ir pīejams: kotra
jaunuo vuorda prīkšskots, puorbaudis i `Ctrl+Z`.

## Lobuot birkys

`Reiki > Spraudni > Muzikys birkys > Lobuot birkys...` voi *Muzika: lobuot birkys...* dzīsmys konteksta izvieļnē (zam
*Spraudni*) ruoda nūsaukumu, izpildeituoju, albumu, albuma izpildeituoju, godu, celiņu, disku i žanru. Ka atzeimātys
vairuokys dzīsmys, lauks ruoda tū, kas vysom ir kūpeigs, i ir tukšs, kur jōs atsaškir: teik īraksteiti tik jiusu
mainēti lauki, kotrā atzeimātajā dzīsmē. Iztukšojūt lauku, kurs beja vysom, itei birka teik nūjimta.

Dzīsmys teik raksteitys pavadīnā, i, ka jūs ir daudz, teik ruodeits progresa lūgs. `Fails > Atsaukt` (`Ctrl+Z`)
atjaunoj vecuos birkys.

Spraudnim vajag Python pakūtni `mutagen`; bez juos komandys ir pelākys i pasoka, kuo deļ.
