# Picha

Programu-jalizi ya photos huonyesha kwenye paneli kile ambacho EXIF ya picha inasema, hubadilisha majina ya picha
kulingana na wakati zilipopigwa, na hubadilisha picha nyingi kwa wakati mmoja. Inahitaji Pillow, maktaba ya picha ya
Python (`pip install Pillow`); bila hiyo amri huwa na rangi hafifu na husema hivyo.

## Kwenye paneli

Kisanduku cha *Usanidi wa safu wima* (`Alt+K`) kina safu wima tatu kwa mwonekano wa kina, zimezimwa mwanzoni:

| Safu wima | Inaonyesha nini |
|---|---|
| *Ilipigwa* | Picha ilipopigwa, kama kamera ilivyorekodi |
| *Kamera* | Mtengenezaji na modeli ya kamera |
| *Pikseli* | Upana na urefu wake, jinsi inavyoonekana (picha ambayo kamera iliirekodi ikiwa imezungushwa huonyeshwa ikiwa imezungushwa) |

`Alt+B` (mpangilio wa kupanga) ina *kwa tarehe ya kupigwa*: picha kuanzia ya zamani zaidi, kisha faili ambazo
hazisemi zilipopigwa.

Picha husomwa tu wakati mojawapo ya safu wima hizi inaonyeshwa, au paneli imepangwa kwa tarehe ya kupigwa, kwa hivyo
programu-jalizi haigharimu chochote katika folda ambayo huzitumii. Picha za JPEG, TIFF, PNG, WebP na (pamoja na
programu-jalizi za Pillow kwa ajili yake) HEIC na AVIF husomwa.

## Kubadilisha jina kwa tarehe ya kupigwa

Chagua picha kisha uchague `Vifaa > Programu-jalizi > Picha (EXIF) > Badilisha jina kwa tarehe ya kupigwa...`, au
kipengee hicho hicho katika menyu ya kubofya kulia ya picha (chini ya *Programu-jalizi*). Hufungua kisanduku cha
kubadilisha majina mengi (`Alt+A`), ambapo tarehe ya kupigwa ya kila picha ndiyo wakati wake na kiolezo cha jina ni
`[Y]-[M]-[D]_[h][m][s]`, kwa hivyo `IMG_4021.jpg` inakuwa `2026-07-14_183302.jpg`. Kila kitu ambacho kisanduku
hufanya kipo: badilisha kiolezo (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), ona kila jina jipya kabla chochote hakijabadilishwa
jina, na tendua ubadilishaji wa majina kwa `Ctrl+Z`. Picha isiyosema ilipopigwa hutumia wakati wa faili yake.

Kiolezo ulichoanza nacho hapa hakihifadhiwi kama cha kisanduku chenyewe: `Alt+A` inayofuata huanza na kile
ulichotumia mara ya mwisho hapo.

## Kubadilisha picha

Chagua picha kisha uchague `Vifaa > Programu-jalizi > Picha (EXIF) > Badilisha picha...`:

| Chaguo | Inafanya nini |
|---|---|
| *Simamisha wima* | Huzungusha kila picha jinsi kamera ilivyorekodi ilivyoshikwa, ili ionekane imesimama sawa kila mahali |
| *Punguza ukubwa* | Hupunguza picha ambayo upande wake mrefu zaidi unazidi idadi ya pikseli iliyotolewa; ndogo zaidi huachwa kama ilivyo |
| *Ondoa metadata* | Huacha nje EXIF (kamera, mipangilio, mahali ilipopigwa) na wasifu wa rangi. Fanya hivi kabla ya kushiriki picha |
| *Hifadhi nyakati za faili* | Faili mpya huhifadhi nyakati za kubadilishwa za asili |
| *Muundo wa faili* | Huhifadhi kama JPEG, PNG, WebP au TIFF, au kila moja katika muundo wake |
| *Ubora* | Kwa JPEG na WebP: 95 haitofautiani sana na asili, chini zaidi ni ndogo zaidi |
| *Andika* | Juu ya asili, au kama faili mpya ambazo majina yake yameongezewa kiambishi (`photo_edited.jpg`) |

Kuhifadhi JPEG tena hupoteza ubora kidogo kila mara, chochote kitakachochaguliwa. Kubadilisha kuwa muundo mwingine
huandika faili mpya (`photo.png`) na huacha asili. Kila picha huandikwa nzima au haiandikwi kabisa: inayoshindwa
huorodheshwa mwishoni, na nyingine hukamilishwa.
