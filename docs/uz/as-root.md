# Root sifatida ishlash

Diskingizdagi qadam ruxsat yetishmagani uchun rad etilsa, Navigator uni root sifatida qayta bajara oladi. U parolni
`sudo` orqali soʻraydi yoki soʻrashni `pkexec` ga qoldiradi. Parol saqlanmaydi, lekin root kirishi oxirgi qadamdan
keyin bir necha daqiqa ochiq turadi va Navigator chiqqanda yopiladi.

## «Root sifatida» savoli

Nusxalash, koʻchirish, oʻchirish, nom oʻzgartirish, jild yoki havola yaratish, atributlarni oʻzgartirish, muharrirda
saqlash yoki faylni oʻqish rad etilsa, xabar *Root sifatida* ni taklif qiladi: davom ettirish uchun yana fayllar
boʻlsa, nusxalash yoki oʻchirishdagidek, *Oʻtkazish* va *Bekor* yonida, aks holda faqat *Bekor* yonida. Uni tanlang,
parolingizni bering va qadam root sifatida qayta bajariladi — shu amalning keyingi har bir qadami ham, qayta
soʻralmasdan.

Oʻqishga ruxsatingiz yoʻq jildga kirish ham xuddi shu savolni beradi. Javob berilsa, panel jildni root sifatida
roʻyxatlaydi: uning yoʻli `root:///path` shaklida koʻrsatiladi, nusxalash, oʻchirish, koʻrish, tahrirlash va
qolganlari u yerda boshqa joydagidek ishlaydi. Root sifatida emas, sizning nomingizdan ishlaydigan buyruqlar,
masalan *Panelga* va *Qattiq havolalarni koʻrsatish*, u yerda xira koʻrsatiladi. Oʻqishga ruxsatingiz bor jildga
chiqish panelni diskka qaytaradi.

## Root kirishi

*Yordamchi dasturlar > Root kirishini koʻtarish* parolni bir marta soʻraydi va root kirishini ochiq tutadi: u yopilgunga
qadar oʻqishga ruxsatingiz yoʻq jild soʻramasdan root sifatida ochiladi, [konsol](console.md) esa panelga ergashadigan
root shellini ishga tushiradi. U ochiq turganda menyu satrida soat yonida, menyu satri yashirin yoki konsol
koʻrinib turganda esa tugmalar satrida *ROOT* koʻrsatiladi.

*Yordamchi dasturlar > Root kirishini yopish* — root kirishi ochiq paytda nomi oʻzgargan xuddi shu band — yoki *ROOT*
ga bosish uni yopadi: root sifatida koʻrib turgan panellar diskka qaytadi, konsol esa oʻz shellingizga qaytadi.

Root kirishi bir muddat ishlatilmasa ham oʻzi yopiladi va Navigator chiqqanda har doim yopiladi.

## Sozlamalar

Sozlamalarning [Tizim](settings.md#tizim) sahifasida:

- *Root kirishi* root boʻlishning usulini tanlaydi: *Avto* `sudo` ni, boʻlmasa `pkexec` ni ishlatadi; *sudo* va
  *pkexec* faqat shuni ishlatadi; *Taklif qilmaslik* uni oʻchiradi. *Taklif qilmaslik* da yoki ikkala dastur ham
  oʻrnatilmagan boʻlsa, hech narsa *Root sifatida* ni taklif qilmaydi.
- *Boʻshda root ochiq qolsin* root kirishi oxirgi qadamdan keyin necha daqiqa ochiq qolishi. `0` boʻlsa, har bir
  amal tugashi bilan yopiladi.

Navigator allaqachon root sifatida ishga tushirilgan boʻlsa, hech narsa taklif qilinmaydi: har bir qadam rootniki.
