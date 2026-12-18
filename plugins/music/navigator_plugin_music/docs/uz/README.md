# Musiqa

Musiqa plagini qoʻshiqlaringizning teglarini oʻqiydi -- MP3, FLAC, Ogg, Opus, M4A va boshqalar --, ularni panellarda
koʻrsatadi, qoʻshiqlarni ular boʻyicha nomlaydi va ularni tahrirlaydi.

## Panellarda

`Parametrlar > Ustunlar` (batafsil koʻrinishda) *Ijrochi*, *Albom*, *Sarlavha*, *Trek* (`3/12`) va *Uzunlik* (`3:45`)
ustunlarini beradi, boshida hammasi oʻchiq. `Alt+B` (saralash tartibi) *albom va trek boʻyicha* tartibini beradi:
albom ijrochisi, albom, disk va trek boʻyicha, albom qanday chalinsa, shunday.

Qoʻshiqlar faqat shu ustunlardan biri koʻrsatilganda yoki panel albom boʻyicha saralanganda oʻqiladi, shuning uchun
ularni ishlatmaydigan jild hech narsaga tushmaydi.

## Teglar boʻyicha nomlash

Qoʻshiqlarni belgilang va `Yordamchi dasturlar > Plaginlar > Musiqa teglari (ID3) > Teglar boʻyicha nomlash...` ni
tanlang (u `Fayl > Nom oʻzgartirish vositalari` ichida ham bor). U koʻp nom oʻzgartirish oynasini (`Alt+A`) ochadi,
unda har bir qoʻshiqning teglari nom niqobining maydonlari boʻladi, niqob esa `[F:track] - [F:title]` bilan
boshlanadi: `track01.mp3` `01 - Hells Bells.mp3` ga aylanadi. Niqobni xohlaganingizcha oʻzgartiring:

| Maydon | Nimani qoʻyadi |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Ijrochi, albom ijrochisi |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albom, qoʻshiq sarlavhasi, uning janri |
| `[F:track]`, `[F:disc]` | Trek raqami, ikki xonali (`03`); disk raqami |
| `[F:year]` | Yil |

Tegdagi `/` (`AC/DC`) `_` ga aylanadi, tegi yoʻq qoʻshiq esa shu maydonni boʻsh qoldiradi. Oyna qiladigan hamma narsa
bor: har bir yangi nomning oldindan koʻrinishi, tekshiruvlar va `Ctrl+Z`.

## Teglarni tahrirlash

`Yordamchi dasturlar > Plaginlar > Musiqa teglari (ID3) > Teglarni tahrirlash...` yoki qoʻshiqning oʻng tugma
menyusidagi *Musiqa: teglarni tahrirlash...* (*Plaginlar* ostida) sarlavha, ijrochi, albom, albom ijrochisi, yil,
trek, disk va janrni koʻrsatadi. Bir nechta qoʻshiq belgilangan boʻlsa, maydon ularning hammasida bir xil boʻlgan
qiymatni koʻrsatadi, farq qiladigan joyda esa boʻsh boʻladi: faqat siz oʻzgartirgan maydonlar har bir belgilangan
qoʻshiqqa yoziladi. Hammasida boʻlgan maydonni boʻshatish oʻsha tegni olib tashlaydi.

Qoʻshiqlar alohida oqimda yoziladi, koʻp boʻlsa jarayon oynasi bilan. `Fayl > Bekor qilish` (`Ctrl+Z`) eski teglarni
qaytaradi.

Plaginga `mutagen` Python paketi kerak; usiz buyruqlar xira boʻladi va buni aytadi.
