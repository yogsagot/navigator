# Snapshotlar

Snapshotlar plagini jild yoki faylning oldingi versiyalarini fayl tizimingiz allaqachon saqlab turgan snapshotlardan koʻrsatadi:

| Turi | Qayerdan olinadi |
|---|---|
| snapper | snapper yaratgan Btrfs snapshotlari (openSUSE, Fedora va boshqalar), sanalari va tavsiflari bilan |
| Timeshift | Timeshift snapshotlari, Btrfs rejimida va rsync rejimida (boshqa diskda ham) |
| ZFS | ZFS dataset snapshotlari |
| `.snapshot` | NetApp yoki boshqa fayl serveri NFS yoki SMB orqali taqdim etadigan snapshotlar |

Hech narsa oʻzgartirilmaydi: snapshotlar faqat oʻqiladi, biror narsani qaytarib olish esa oddiy nusxalashdir.

## Oldingi versiyalar

`Disk > Plaginlar > Oldingi versiyalar...` faol panel jildini oʻz ichiga olgan snapshotlarni eng yangisidan boshlab, sanasi, turi, nomi va tavsifi bilan roʻyxat qiladi. Jild paydo boʻlishidan oldin olingan snapshotda *(oʻshanda yoʻq edi)* deb yoziladi. Birini tanlang: faol panel jildning oʻsha snapshotdagi holatiga, ikkinchi panel esa jildning hozirgi holatiga oʻtadi. Faylni tiklash uchun uni `F5` bilan narigi tomonga nusxalang.

Panel allaqachon snapshot ichida boʻlsa, roʻyxat *Joriy versiya* bilan boshlanadi; u panelni jildning hozirgi holatiga qaytaradi.

## Snapshot bilan solishtirish

`Disk > Plaginlar > Snapshot bilan solishtirish...` xuddi shu tarzda snapshot soʻraydi, panellarni yonma-yon qoʻyadi va *Sinxronlash* oynasini ochadi: snapshot bilan hozirgi holat orasida farq qiladigan har bir fayl, ikkala daraxtning eng ichkarisigacha. Undagi `F5` tanlangan tomonni narigi tomonga nusxalaydi, xuddi `Jildlarni solishtirish` dagidek.

## Fayl versiyalari

Faylning oʻng tugma menyusidagi (*Plaginlar* ostida) *Bu fayl versiyalari* shu faylning nusxasi bor har bir snapshotdagi nusxasini eng yangisidan boshlab roʻyxat qiladi. Ularning hajmi va sanalari qaysilari farq qilishini koʻrsatadi. `F3` birini koʻrsatadi, `F5` uni qaytarib nusxalaydi, `..` esa jildga qaytaradi.

## Hech narsa topilmasa

- Jild snapshotlarsiz fayl tizimida joylashgan (ext4, LVM snapshotlarisiz XFS): koʻrsatadigan hech narsa yoʻq.
- Snapshotlar root ga tegishli. openSUSE da `/.snapshots` ni faqat root oʻqiy oladi va plagin hech narsa topmaslik oʻrniga shuni aytadi. Ularni koʻrish uchun Navigator ni root sifatida ishga tushiring yoki foydalanuvchingizga snapshotlarni oʻqishga ruxsat bering.
- ZFS snapshotlari ichiga qaralmasdan nomi boʻyicha roʻyxat qilinadi, shuning uchun jild paydo boʻlishidan oldin olingan snapshot faqat uni ochganingizda aniqlanadi.
