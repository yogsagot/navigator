# Fotot

Shtojca photos shfaq në panele atë që thotë EXIF-i i një fotoje, riemërton fotot sipas kohës kur janë bërë dhe
transformon shumë foto njëherësh. Ka nevojë për Pillow, bibliotekën e imazheve të Python-it (`pip install Pillow`);
pa të komandat janë gri dhe e thonë këtë.

## Në panele

Kutia *Cilësimi i kolonave* (`Alt+K`) ka tri kolona për pamjen e detajuar, të fikura në fillim:

| Kolona | Çfarë shfaq |
|---|---|
| *Marrë* | Kur është bërë fotoja, siç e regjistroi kamera |
| *Kamera* | Prodhuesin dhe modelin e kamerës |
| *Pikselat* | Gjerësinë dhe lartësinë e saj, ashtu siç shihet (një foto që kamera e regjistroi të rrotulluar shfaqet e rrotulluar) |

`Alt+B` (renditja) ka *sipas datës së fotografimit*: fotot nga më e vjetra, pastaj skedarët që nuk thonë kur janë
bërë.

Fotot lexohen vetëm kur shfaqet njëra nga këto kolona, ose kur paneli renditet sipas datës së fotografimit, kështu që
shtojca nuk kushton asgjë në një dosje ku nuk i përdorni. Lexohen fotot JPEG, TIFF, PNG, WebP dhe (me shtojcat e
Pillow-it për to) HEIC dhe AVIF.

## Riemërtimi sipas datës së fotografimit

Zgjidhni fotot dhe zgjidhni `Mjetet > Shtojcat > Fotot (EXIF) > Riemërto sipas datës së fotografimit...`, ose të
njëjtin zë në menynë e klikimit të djathtë të një fotoje (nën *Shtojcat*). Hapet kutia e riemërtimit të shumëfishtë
(`Alt+A`) me datën e fotografimit të çdo fotoje si kohën e saj dhe maskën e emrit `[Y]-[M]-[D]_[h][m][s]`, kështu që
`IMG_4021.jpg` bëhet `2026-07-14_183302.jpg`. Gjithçka që bën kutia është aty: ndryshoni maskën (`[Y][M][D]_[C:3]`,
`[N]_[Y]`...), shihni çdo emër të ri para se të riemërtohet ndonjë gjë dhe zhbëni riemërtimin me `Ctrl+Z`. Një foto
që nuk thotë kur është bërë përdor kohën e skedarit të saj.

Maska me të cilën filluat këtu nuk ruhet si maska e vetë kutisë: `Alt+A` i radhës fillon nga ajo që përdorët aty
herën e fundit.

## Transformimi i fotove

Zgjidhni fotot dhe zgjidhni `Mjetet > Shtojcat > Fotot (EXIF) > Transformo fotot...`:

| Zgjedhja | Çfarë bën |
|---|---|
| *Drejto* | Rrotullon çdo foto ashtu siç e regjistroi kamera se ishte mbajtur, që të shfaqet drejt kudo |
| *Zvogëlo* | Zvogëlon një foto, ana më e gjatë e së cilës ka më shumë piksela se numri i dhënë; një më e vogël lihet siç është |
| *Hiq metadatat* | Lë jashtë EXIF-in (kamerën, cilësimet, vendin ku është bërë) dhe profilin e ngjyrave. Bëjeni këtë para se të ndani fotot |
| *Ruaj kohët e skedarit* | Skedarët e rinj ruajnë kohët e ndryshimit të origjinaleve |
| *Formati i skedarit* | Ruan si JPEG, PNG, WebP ose TIFF, ose secilën në formatin e vet |
| *Cilësia* | Për JPEG dhe WebP: 95 mezi dallohet nga origjinali, më e ulët është më e vogël |
| *Shkruaj* | Mbi origjinalet, ose si skedarë të rinj, emrave të të cilëve u shtohet prapashtesa (`photo_edited.jpg`) |

Ruajtja sërish e një JPEG-u humb pak cilësi çdo herë, çfarëdo që të zgjidhet. Shndërrimi në një format tjetër shkruan
një skedar të ri (`photo.png`) dhe e lë origjinalin. Çdo foto shkruhet e plotë ose aspak: ajo që dështon renditet në
fund, dhe të tjerat kryhen.
