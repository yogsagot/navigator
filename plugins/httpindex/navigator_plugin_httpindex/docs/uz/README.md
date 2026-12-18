# HTTP jildlar

HTTP jildlar plagini veb-serverning jild roʻyxatini panelda ochadi: Apache, nginx, lighttpd, Caddy yoki
`python -m http.server` jild uchun yaratadigan sahifalar, masalan, distributivning koʻzgusi, yigʻish serverining
yuklab olishlari yoki hamkasbingizning ulashilgan jildi. Ularning fayllari jild fayllari kabi roʻyxatlanadi. `F3`
birini koʻrsatadi, `F5` fayllarni boshqa panelga nusxalaydi, `Enter` esa jildga kiradi.

## Ochish

- `Yordamchi dasturlar > Ulanish > HTTP jild...` yoki `Alt+F1`/`Alt+F2` oynasida *Havola* ostidagi *HTTP jild...*:
  manzilni yozing, masalan, `https://mirror.example.org/pub/`.
- Ishga tushirishda buyruq satrida: `nav https://mirror.example.org/pub/`.

`Alt+H` (Uzish) uni har qanday ulanish kabi yopadi.

## Nima koʻrsatiladi

Nomlar sahifadagi havolalardan olinadi: shu jilddagi biror narsaga olib boradigan har bir havola bitta yozuv, `/`
bilan tugaydigani esa jild. Boshqa joylarga olib boradigan havolalar, sahifaning saralash havolalari va uning ota
jildi tashlab ketiladi. Vaqt va hajm sahifa koʻrsatganidek boʻladi. Koʻp serverlar hajmni yaxlitlaydi (`12K`),
shuning uchun paneldagi hajmlar taxminiy boʻlishi mumkin; koʻrish yoki nusxalashda ishlatiladigan hajm serverning
aniq hajmidir.

Server ruxsat bersa, `F3` katta faylni qism-qism oʻqiydi, shuning uchun katta fayl darhol ochiladi. Aks holda fayl
avval toʻliq olinadi. Hech narsa yozib boʻlmaydi: panelga nusxalash, oʻchirish, nomini oʻzgartirish va jild yaratish
nofaol.

## Parollar

Parol soʻraydigan server uchun manzilda login boʻlishi kerak: `https://ann@files.example.org/private/`. Keyin
Navigator parolni soʻraydi, *Kalitlar omborida saqlash* esa uni ish stolining kalitlar omborida saqlaydi. U faqat shu
serverga yuboriladi va server yoʻnaltiradigan boshqa joyga uzatilmaydi.

Parol kerak boʻlgan har qanday narsa uchun `https://` manzillarini afzal koʻring: `http://` orqali parol
shifrlanmagan holda uzatiladi.
