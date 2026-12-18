# Teglar

Teglar plagini fayl va jildlarga oʻz soʻzlaringizdan teg qoʻyish ("ish", "hisob-fakturalar", "oʻqish kerak") va keyin ularni teg boʻyicha qayta topish imkonini beradi. Bu teglar KDE ning Dolphin dasturi ishlatadigan teglardir: ular har bir fayl bilan birga uning `user.xdg.tags` kengaytirilgan atributida saqlanadi, shuning uchun Navigatorda qoʻyilgan teg Dolphinda koʻrinadi va aksincha, fayl xuddi shu turdagi diskda nusxalanganda yoki koʻchirilganda esa teglar u bilan birga oʻtadi.

## Teglarni koʻrish

- Panellarda teg qoʻyilgan nomdan keyin `•` turadi.
- *Ustunlarni sozlash* oynasida (`Alt+K`) batafsil koʻrinish uchun *Teglar* ustuni bor; u boshida oʻchiq va har bir faylning teglarini koʻrsatadi.
- `Alt+B` (saralash tartibi) *teglar boʻyicha* tartibini beradi: avval teg qoʻyilgan fayllar, teglari boʻyicha guruhlangan holda, tegsizlari esa oxirida.

## Teg qoʻyish

Fayllarni belgilang (yoki kursorni bittasiga qoʻying) va `Yordamchi dasturlar > Plaginlar > Teglar > Teg qoʻyish...` ni yoki panelning oʻng tugma menyusida (*Plaginlar* ostida) *Teglar...* ni tanlang. Oynada barcha fayllarning umumiy teglari vergul bilan ajratilgan holda koʻrsatiladi. Ularni oʻzgartiring va `Enter` ni bosing:

- qoʻshgan tegingiz har bir belgilangan faylga qoʻshiladi;
- olib tashlagan tegingiz har bir belgilangan fayldan olib tashlanadi;
- har bir faylning boshqa teglari oʻzgarmaydi.

Satrni tozalash umumiy teglarni olib tashlaydi. Tegda vergul boʻlishi mumkin emas.

Teglar fayl atributlari kabi yoziladi (`Alt+E`), shuning uchun fayllaringizni himoya qiladigan plagin buni rad etishi mumkin, ruxsatingiz yetmagan joyda esa *Root sifatida* taklif qilinadi. `Fayl > Bekor qilish` (`Ctrl+Z`) teglarni avvalgi holiga qaytaradi.

## Teg boʻyicha qidirish

`Yordamchi dasturlar > Plaginlar > Teglar > Teg boʻyicha qidirish...` tegni soʻraydi va panel jildi ostidagi shu tegga ega barcha fayl va jildlarni harflarning katta-kichikligidan qatʼi nazar roʻyxatlaydi (`Red` `red` ni topadi). Bu roʻyxat qidiruv roʻyxatidir: fayllar bilan istalgan paneldagidek ishlang, `..` esa sizni orqaga qaytaradi.

## Teglar qayerda ishlaydi

Faqat shu kompyuter diskidagi fayllarda va faqat fayl tizimi kengaytirilgan atributlarni saqlaydigan joyda. Linux ning odatiy fayl tizimlari ularni saqlaydi (ext4, Btrfs, XFS va yangi yadrolarda tmpfs); FAT va exFAT disklari saqlamaydi, ayrim tarmoq ulashmalari ham saqlamaydi. U yerdagi faylda shunchaki teg boʻlmaydi. Arxivlar va masofaviy panellarda ham teg yoʻq.
