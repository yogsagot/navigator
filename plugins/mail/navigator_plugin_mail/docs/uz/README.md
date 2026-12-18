# Pochta

Pochta plagini pochta fayllarini Navigator zip ni qanday ochsa, shunday ochadi: `.eml` (bitta xat) yoki `.mbox`
(koʻp xatli pochta qutisi) ustida `Enter` uning ichiga kiradi. Ichidagini `F3` bilan koʻring, ilovalarni esa `F5` bilan
ikkinchi panelga nusxalang. Ichidagi hech narsani oʻzgartirib boʻlmaydi.

## Ichida nima bor

`.mbox` har bir xat uchun bitta jildni saqlaydi, ular xatlarning fayldagi tartibida raqamlanadi, sanasi va mavzusi
bilan: `12 2026-12-01 Noyabr uchun hisob-faktura`. `.eml` xuddi shu fayllarni bevosita saqlaydi.

| Fayl | Bu nima |
|---|---|
| `message.txt` | Kimdan va kimga, sana va mavzu, soʻngra xatning matni |
| `message.html` | Xatning HTML versiyasi, agar u boʻlsa (`F3` uni joylashtirilgan holda koʻrsatadi) |
| `message.eml` | Xat fayldagi holicha, sarlavhalari bilan birga |
| Har bir ilova | Oʻz nomi bilan. Bir xil nomli ikki ilova raqamlanadi (`data (2).csv`); nomsiz ilova `attachment-N` deb ataladi |
| Uzatilgan xat | `Subject.eml` sifatida, `Enter` navbati kelganda uning ham ichiga kiradi |

## Boshqa pochta fayllari

Bu kengaytmalarning birortasi boʻlmagan pochta fayli -- Thunderbird ning `Inbox` fayli, Maildir ning bitta fayli -- uning
ustida `Ctrl+PgDn` (`Fayl > Arxiv > Arxivni ochish`) bilan ochiladi.

Katta pochta qutisi ochilganda bir marta oʻqiladi, buni `Esc` toʻxtata oladigan oyna ostida.

## Sozlamalar

`navigator.ini` dagi `[plugin_mail] enter_opens_mail` (boshida yoqilgan): oʻchirilgan boʻlsa, `.eml` yoki `.mbox`
ustida `Enter` uni boshqa har qanday fayl kabi pochta dasturingizda ochadi; `Ctrl+PgDn` esa baribir ichiga kiradi.
Oʻzgarish keyingi ishga tushirishda kuchga kiradi.
