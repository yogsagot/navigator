# Şifreleme

*Dosya > Kodlama > Şifreleme*, dosyaları GnuPG (`gpg`) ya da `age` ile şifreler ve şifrelerini çözer. Kurulu
olmayan bir program soluk gösterilir.

![Dosyaları şifrele kutusu: program, bir parola ya da alıcıların anahtarları ve iki seçenek](shots/encryption.svg)

*Şifrele*, işaretli dosyalar ve işaretli bir dizinin içindeki her şey üzerinde çalışır. Her dosya kendi yanına
`NAME.gpg` ya da `NAME.age` olarak yazılır.

- *Program*: *GnuPG (gpg)* ya da *age*.
- *Şifreleme*: iki kez yazılan bir *Parola* ile ya da *Alıcı anahtarları* ile. Alıcılar boşluklarla ayrılır:
  gpg için anahtar kimlikleri ya da parmak izleri, age için anahtarlar ya da anahtar dosyaları. *Anahtar*
  gpg'nin anahtarlarından seçer.
- *ASCII zırhı*, şifrelenmiş dosyaları metin olarak yazar; gpg bunları `NAME.asc` olarak adlandırır.
- *Özgünleri sil*, şifrelenmiş kopyası yazıldıktan sonra her dosyayı kaldırır.

*Şifreyi çöz*, işaretli şifrelenmiş dosyalar ya da imleçteki dosya üzerinde çalışır ve her birini, sonu olmadan
adıyla, kendi yanına geri yazar. Parola yalnızca bir dosya gerektirdiğinde ve hepsi için bir kez sorulur.
