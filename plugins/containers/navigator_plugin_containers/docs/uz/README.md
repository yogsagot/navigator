# Konteynerlar va Android

Konteynerlar va Android plagini ishlab turgan Docker yoki Podman konteyneri ichidagi yoxud Android telefon yoki
planshetidagi fayllarni panelda ochadi: ularni koʻzdan kechiring, koʻring va tahrirlang, `F5` bilan fayllarni
ichkariga va tashqariga nusxalang. U yerda shell ham ochadi. Har bir qadam buyruq ishga tushiradi: `docker exec`,
`podman exec` yoki `adb shell`, shuning uchun buyruq oʻrnatilgan boʻlishi kerak. Buyrugʻi yoʻq band kulrang
boʻladi, uning maslahati esa nimani oʻrnatish kerakligini aytadi.

## Konteyner yoki qurilmani ochish

`Yordamchi dasturlar > Ulanish > Docker konteyneri...`, *Podman konteyneri...* yoki *Android qurilmasi (adb)...*
(ular `Alt+F1`/`Alt+F2` oynasida *Havola* ostida ham bor) boshqa protokollarniki kabi ulanishlar menejerini ochadi.
Saqlangan ulanishlaringiz ostida u hozir mavjud narsalarni roʻyxatlaydi: ishlab turgan konteynerlarni obrazlari bilan
yoki ulangan qurilmalarni modellari bilan. Birini tanlang va *Bogʻlanish* tugmasini bosing. `Ctrl+R` roʻyxatni qayta
oʻqiydi, *Yangi* esa tanlanganini saqlangan ulanish sifatida saqlab qoʻyadi.

| Satr | Bu nima |
|---|---|
| *Konteyner* | Konteyner nomi yoki ID si |
| *Foydalanuvchi* | Konteyner ichida kim nomidan ishga tushirish (`exec -u`). Boʻsh boʻlsa, konteynerning oʻz foydalanuvchisi |
| *Seriya №* | Qurilmaning seriya raqami, `adb devices` uni qanday koʻrsatsa shunday. Tarmoqdagi qurilmada porti ham boʻladi |
| *Jild* | Panel qayerdan boshlanadi. Boʻsh boʻlsa, konteynerning ishchi jildi yoki qurilmada `/sdcard` |

Buyruq satridan: `nav docker://web/srv`, `nav podman://box/` yoki `nav adb://R58M123ABC/sdcard/DCIM`.

Qurilmada USB orqali sozlash (USB debugging) yoqilgan va bu kompyuterga ruxsat berilgan boʻlishi kerak. Hali ruxsat
bermagan qurilma *unauthorized* deb koʻrsatiladi; qurilmada ruxsat bering, soʻng yana urinib koʻring.

## Nimalar ishlaydi

Koʻrish, tahrirlash, ichkariga va tashqariga nusxalash, jild yaratish, nomini oʻzgartirish, oʻchirish, atributlar va
havolalar serverdagidek hammasi ishlaydi. Konteyner fayllarini oʻqish uchun unda shell (`sh`) va odatiy vositalar
(`ls`, `stat`, `cat`) boʻlishi kerak; ularsiz qurilgan konteynerni ochib boʻlmaydi, Navigator buni aytadi.
Koʻrsatilib turganda toʻxtagan konteyner ulanishni yopadi va panel diskka qaytadi.

## U yerda shell

`Yordamchi dasturlar > Masofaviy shell > Docker konteyneri...`, *Podman konteyneri...* yoki *Android qurilmasi
(adb)...* xuddi shu ulanishlar menejerida joy tanlaydi va u yerda oynada shell ochadi: foydalanuvchining login shelli
bilan `docker exec -it` yoki `adb shell`, tanlangan jildda. Shell tugaganda oyna yopiladi, buyruqning oʻzi
muvaffaqiyatsiz boʻlganda esa sababini oʻqiy olishingiz uchun ochiq qoladi.
