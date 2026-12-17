# Zaxira nusxalar

backups plagini [restic](https://restic.net) va [BorgBackup](https://www.borgbackup.org) omborlarini panelda ochadi.
Omborning snapshotlari jildlar sifatida koʻrsatiladi, har birining ichida esa u saqlagan narsalar bor. `F3` faylni
oʻsha paytdagi holatida koʻrsatadi, `F5` esa fayllar va jildlarni boshqa panelga nusxalaydi: butun snapshotni
tiklamasdan, faqat kerakli narsani tiklashingiz mumkin. Bu yerdan ombordagi hech narsani oʻzgartirib boʻlmaydi.

Plagin `restic` yoki `borg` buyrugʻini oʻzi ishga tushiradi, shuning uchun siz foydalanadigani oʻrnatilgan boʻlishi
kerak. Yoʻq buyruq oʻz menyu bandini kulrang qiladi va u nimani oʻrnatish kerakligini aytadi.

## Omborni ochish

- `Yordamchi dasturlar > Ulanish > restic ombori...` yoki `borg ombori...`, yoxud `Alt+F1`/`Alt+F2` oynasida
  *Havola* ostidagi xuddi shu bandlar. Omborni vositaga qanday bersangiz, shunday yozing: `/srv/backup` kabi jild
  yoki `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` yoki `ssh://ann@nas/./borg` kabi masofaviy ombor.
- Paneldagi ombor jildida oʻng tugma menyusining *Plaginlar > Zaxira omborini ochish* bandi.

`Alt+H` (*Uzish*) uni har qanday ulanish kabi yopadi.

## Nima koʻrsatiladi

| Qayerda | Nima |
|---|---|
| Ildiz | restic: har bir snapshot, olingan vaqti va qisqa identifikatori boʻyicha nomlangan (`2026-12-08_101500_ab12cd34`). borg: har bir arxiv oʻz nomi bilan |
| Snapshot ichida | U saqlagan fayllar va jildlar, oʻlchamlari, vaqtlari va ruxsatlari bilan; havolalar qayerga koʻrsatganini koʻrsatadi |

restic bir vaqtda bitta jildni roʻyxatlaydi, shuning uchun juda katta snapshot ham tez ochiladi. borg arxivni faqat
butunligicha roʻyxatlay oladi, shuning uchun borg arxiviga birinchi qadam uning barcha fayl nomlarini oʻqiydi (bir
marta: roʻyxat saqlab qolinadi). Katta arxiv biroz vaqt olishi mumkin.

`F3` avval faylni toʻliq olib keladi, chunki ikkala vosita ham faylning bir qismini oʻqiy olmaydi.

## Parollar

Ombor shifrlangan boʻlsa, Navigator uning parolini soʻraydi (borg uni passphrase deb ataydi), *Kalitlar omborida
saqlash* esa uni ish stolining kalitlar omborida saqlaydi. Parol vositaga uning muhiti orqali yetib boradi
(`RESTIC_PASSWORD`, `BORG_PASSPHRASE`), hech qachon boshqa dasturlar koʻra oladigan buyruq satri orqali emas.

Agar muhitingiz vositaga parolini allaqachon bersa (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` va shu kabilar), hech narsa soʻralmaydi.

Plagin restic omborlarini qulflamasdan oʻqiydi (`--no-lock`), shuning uchun zaxiralash davom etayotganda ham koʻrib
chiqishi mumkin. borg uchun 1.x buyruq satri ishlatiladi.
