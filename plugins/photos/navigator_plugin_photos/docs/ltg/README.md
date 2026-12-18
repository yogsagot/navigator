# Foto

Foto spraudnis paneļūs ruoda, kū soka attāla EXIF, puorsauc attālus piec jūs uzjimšonys laika i puorveidoj daudzus
attālus vīnā reizē. Jam vajag Pillow, Python attālu apstruodis bibliotekys (`pip install Pillow`); bez juos komandys ir
palākys i pasoka, kaida dēļ.

## Paneļūs

Lūgs *Kolonu īstateišona* (`Alt+K`) detalizātajam skotam pīduovoj treis kolonys, suokumā izslāgtys:

| Kolona | Kū jei ruoda |
|---|---|
| *Uzjimts* | Kod attāls uzjimts, kai tū īraksteja kamera |
| *Kamera* | Kamerys raživuotuoju i modeli |
| *Pikseli* | Juo plotumu i augstumu, kai jis redzams (attāls, kū kamera īraksteja kai pagrīztu, ir paruodeits pagrīzts) |

`Alt+B` (kuortuošona) pīduovoj *piec uzjimšonys datuma*: attāli nu vacuokuo, tod faili, kuri napasoka, kod jī uzjimti.

Attāli teik nūlaseiti tik tod, kod redzama kaida nu itūs kolonu voi paneļs ir sakuortuots piec uzjimšonys datuma, tod
direktorejā, kur jūs naizmontojat, spraudnis nikuo namaksoj. Teik laseiti JPEG, TIFF, PNG, WebP i (ar Pillow spraudnim
jim) HEIC i AVIF attāli.

## Puorsaukšona piec uzjimšonys datuma

Atzeimejit attālus i izavielejit `Reiki > Spraudni > Foto (EXIF) > Puorsaukt piec uzjimšonys datuma...` voi tū pošu
vīnumu attāla konteksta izvieļnē (zam *Spraudni*). Tys attaisa grupys puorsaukšonys lūgu (`Alt+A`), kurā kotra attāla
uzjimšonys datums ir juo laiks i vuorda maska ir `[Y]-[M]-[D]_[h][m][s]`, tod `IMG_4021.jpg` palīk par
`2026-07-14_183302.jpg`. Vyss, kū lūgs dora, ir pīejams: mainit masku (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), verit kotru
jaunū vuordu, pyrma kas teik puorsaukts, i atsaucit puorsaukšonu ar `Ctrl+Z`. Attāls, kurs napasoka, kod jis uzjimts,
izmontoj sova faila laiku.

Maska, ar kuru ite suocet, nateik saglobuota kai lūga poša maska: nuokamais `Alt+A` suocās ar tū, kū tur izmontuojot
pādejū.

## Attālu puorveiduošona

Atzeimejit attālus i izavielejit `Reiki > Spraudni > Foto (EXIF) > Puorveiduot attālus...`:

| Izviele | Kū jei dora |
|---|---|
| *Pagrīzt stuovus* | Pagrīž kotru attālu tai, kai kamera īraksteja, ka jei tyka turāta, kab jis vysur byutu redzams pareizi |
| *Samazynuot* | Samazynoj attālu, kura garuokuo mola ir vairuok par nūruodeitū pikseļu skaitu; mozuoks palīk, kaids ir |
| *Nūjimt metadatus* | Izlaiž EXIF (kamera, īstatejumi, uzjimšonys vīta) i kruosu profilu. Darit tū pyrma attālu daleišonys |
| *Saglobuot failu laikus* | Jaunī faili saglobuoj originalu izmaiņu laikus |
| *Faila formats* | Saglobuoj kai JPEG, PNG, WebP voi TIFF, voi kotru tuo poša formatā |
| *Kvalitate* | JPEG i WebP: 95 gondreiž naatsškir nu originala, zamuoka ir mozuoka |
| *Raksteit* | Puori originalim voi kai jaunus failus, kuru vuordim pīlikts sufikss (`photo_edited.jpg`) |

JPEG saglobuošona nu jauna kotru reizi zaudej drusku kvalitatis, lai kū ari izavielātu. Puorveiduošona cytā formatā
roksta jaunu failu (`photo.png`) i atstuoj originalu. Kotrs attāls teik īrakstets vasals voi nimoz: tys, kurs naizadūd,
teik uzskaiteits beiguos, i puorejī teik izdareiti.
