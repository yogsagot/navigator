# Fotografije

Dodatak photos prikazuje na pločama što kaže EXIF slike, preimenuje slike prema tome kada su snimljene i preoblikuje
mnogo slika odjednom. Treba mu Pillow, Pythonova biblioteka za obradu slika (`pip install Pillow`); bez nje su
naredbe zasivljene i to navode.

## Na pločama

Okvir *Postavljanje stupaca* (`Alt+K`) ima tri stupca za detaljni prikaz, isprva isključena:

| Stupac | Što prikazuje |
|---|---|
| *Snimljeno* | Kada je slika snimljena, kako je zabilježio fotoaparat |
| *Fotoaparat* | Proizvođač i model fotoaparata |
| *Pikseli* | Njezina širina i visina, onako kako se vidi (slika koju je fotoaparat zabilježio kao zakrenutu prikazuje se zakrenuta) |

`Alt+B` (redoslijed) ima *po datumu snimanja*: slike od najstarije, a zatim datoteke koje ne kažu kada su snimljene.

Slike se čitaju samo dok je prikazan jedan od tih stupaca ili je ploča poredana po datumu snimanja, pa dodatak ne
stoji ništa u mapi u kojoj ih ne koristite. Čitaju se slike JPEG, TIFF, PNG, WebP te (s Pillowovim dodacima za njih)
HEIC i AVIF.

## Preimenovanje po datumu snimanja

Odaberite slike i izaberite `Alati > Dodaci > Fotografije (EXIF) > Preimenuj po datumu snimanja...` ili istu stavku u
izborniku desnog klika na slici (pod *Dodaci*). Otvara se okvir višestrukog preimenovanja (`Alt+A`) s datumom
snimanja svake slike kao njezinim vremenom i maskom naziva `[Y]-[M]-[D]_[h][m][s]`, pa `IMG_4021.jpg` postaje
`2026-07-14_183302.jpg`. Sve što okvir radi dostupno je: promjena maske (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), pregled
svakog novog naziva prije nego što se išta preimenuje i poništavanje preimenovanja s `Ctrl+Z`. Slika koja ne kaže kada
je snimljena koristi vrijeme svoje datoteke.

Maska s kojom ste ovdje počeli ne pamti se kao vlastita maska okvira: sljedeći `Alt+A` počinje od onoga što ste ondje
posljednje koristili.

## Preoblikovanje slika

Odaberite slike i izaberite `Alati > Dodaci > Fotografije (EXIF) > Preoblikuj slike...`:

| Izbor | Što radi |
|---|---|
| *Uspravi* | Zakreće svaku sliku onako kako je fotoaparat zabilježio da je bio držan, pa se svugdje prikazuje ispravno okrenuta |
| *Smanji* | Smanjuje sliku čija je najdulja stranica veća od zadanog broja piksela; manja ostaje kakva jest |
| *Ukloni metapodatke* | Izostavlja EXIF (fotoaparat, postavke, mjesto snimanja) i profil boja. Učinite to prije dijeljenja slika |
| *Zadrži vremena datoteka* | Nove datoteke zadržavaju vremena izmjene izvornika |
| *Format datoteke* | Sprema kao JPEG, PNG, WebP ili TIFF, ili svaku u njezinu vlastitom formatu |
| *Kvaliteta* | Za JPEG i WebP: 95 se jedva razlikuje od izvornika, niže je manje |
| *Zapiši* | Preko izvornika ili kao nove datoteke čijim je nazivima dodan sufiks (`photo_edited.jpg`) |

Ponovno spremanje JPEG-a svaki put gubi malo kvalitete, što god bilo odabrano. Pretvaranje u drugi format zapisuje
novu datoteku (`photo.png`) i ostavlja izvornik. Svaka se slika zapisuje cijela ili nikako: ona koja ne uspije
navodi se na kraju, a ostale se obrade.
