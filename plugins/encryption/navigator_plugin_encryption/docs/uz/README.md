# Shifrlash

*Fayl > Kodlash > Shifrlash* fayllarni GnuPG (`gpg`) yoki `age` bilan shifrlaydi va shifrini ochadi. Oʻrnatilmagan
dastur xira koʻrsatiladi.

![Fayllarni shifrlash oynasi: dastur, parol iborasi yoki oluvchilar kalitlari va ikkita parametr](shots/encryption.svg)

*Shifrlash* belgilangan fayllarga va belgilangan jild ichidagi hamma narsaga ishlaydi. Har bir fayl oʻz yoniga
`NAME.gpg` yoki `NAME.age` sifatida yoziladi.

- *Dastur* — *GnuPG (gpg)* yoki *age*.
- *Kimga shifrlash*: ikki marta yoziladigan *Parol iborasi* ga yoki *Oluvchilar kalitlari* ga. Oluvchilar boʻshliq bilan
  ajratiladi: gpg uchun kalit ID lari yoki barmoq izlari, age uchun kalitlar yoki kalit fayllari. *Kalitlar...* gpg
  kalitlaridan tanlaydi.
- *ASCII zirh* shifrlangan fayllarni matn sifatida yozadi; gpg ularni `NAME.asc` deb nomlaydi.
- *Asl nusxalarni oʻchirish* shifrlangan nusxasi yozilgach har bir faylni olib tashlaydi.

*Shifrni ochish* belgilangan shifrlangan fayllarga yoki kursor turgan faylga ishlaydi va har birini oʻz yoniga
tugallanishi olib tashlangan nom bilan qayta yozadi. Parol iborasi faqat fayl talab qilganda soʻraladi va hammasi
uchun bir marta.
