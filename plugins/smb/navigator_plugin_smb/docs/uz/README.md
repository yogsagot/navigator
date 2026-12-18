# SMB (Windows umumiy papkasi)

SMB plagini Windows yoki Samba umumiy papkasining fayllarini panelda ochadi: ularni koʻzdan kechiring, fayllarni
koʻring va tahrirlang, `F5` bilan ichkariga va tashqariga nusxalang. Unga `smbprotocol` Python paketi kerak, u plagin
oʻrnatilganda birga keladi.

## Umumiy papkani ochish

`Yordamchi dasturlar > Ulanish > SMB (Windows umumiy papkasi)...` (yoki `Alt+F1`/`Alt+F2` oynasida *Havola* ostidagi *SMB*)
boshqa protokollarniki kabi ulanishlar menejerini ochadi (Yordamning *Ulanishlar* sahifasi). *Umumiy papka/jild*
satridagi birinchi nom umumiy papka, undan keyingisi esa uning ichidagi katalog: `public/docs`. Boʻsh qoldirilsa,
panel serverning umumiy papkalarini roʻyxatlaydi.

Server parol talab qilsa, parol soʻraladi va uni ish stolining kalitlar omborida saqlash mumkin. *Login* boʻlmasa,
Navigator mehmon sifatida yoki sizda allaqachon bor Kerberos chiptasi bilan ulanadi.

Buyruq satridan: `nav smb://user@server/share/dir`.

## Nimalar ishlaydi

Roʻyxatlash, koʻrish, tahrirlash, ichkariga va tashqariga nusxalash, katalog yaratish, nomini oʻzgartirish va
oʻchirish diskdagidek ishlaydi. Windows ruxsatlari koʻrsatilmaydi va oʻzgartirilmaydi.
