# IRC mijoz

![IRC tarmogʻining oynasi: uning holati, har bir kanal va har bir shaxsiy suhbat uchun varaq, kanal qatorlari va yonida uning aʼzolari, va yozish qatori](shots/irc-channel.svg)

IRC mijoz IRC da mIRC kabi gaplashadi: har bir tarmoq uchun bitta oyna, unda tarmoq holati varagʻi hamda har bir kanal
va har bir shaxsiy suhbat (*query*) uchun bittadan varaq. Kanal aʼzolari uning qatorlari yonida roʻyxat qilinadi, pastki
qatorda yozilgan narsa esa koʻrsatilgan varaqda aytiladi, yoki u `/command` boʻlsa, bajariladi.
*Yordamchi dasturlar > Plaginlar > IRC mijoz* ichida:

| Band | Nima qiladi |
|---|---|
| *Ulanish...* | Saqlangan tarmoq, yoki yozilgan server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`) va olinadigan taxallus |
| *Tarmoqlar...* | Saqlangan tarmoqlar: ularning serverlari, taxalluslari, parollari va ular qoʻshiladigan kanallar |
| *Uzatmalar* | DCC orqali olingan va yuborilgan fayllar, har biri qanchalik borgani yoki qanday tugagani |

Allaqachon ochiq tarmoq qayta ochilmaydi, oldinga chiqariladi. Portsiz yozilgan serverga 6697 da TLS bilan ulaniladi;
port oldidagi `+` oʻsha portda TLS soʻraydi, 6697 va 7000 da esa TLS doim bor.

## IRC oynasi

Varaqlar eng yuqori qatorda: avval tarmoq holati, keyin kanallar va shaxsiy suhbatlar ochilgan tartibida. Yangi narsasi
bor varaq belgilanadi; mijoz endi unda boʻlmagan kanal qavs ichida koʻrsatiladi. Varaqlar ostidagi qator — kanal mavzusi,
holatda esa server va uning kechikishi.

| Tugma | Nima qiladi |
|---|---|
| `Enter` | Yozilganni aytish, yoki `/command` ni bajarish |
| `Up`, `Down` | Bu varaqda avval yozilganlar |
| `Tab` | Kursor oldidagi soʻzni toʻldirish: taxallus (oxirgi gapirganlar birinchi; qator boshida ortidan `: `), `#channel` yoki `/command`. Yana `Tab` keyingisini taklif qiladi |
| `PgUp`, `PgDn` | Qatorlarni aylantirish; yuqoriga aylantirilganda kelganlar pastki oʻng burchakda sanaladi |
| `Ctrl+End` | Eng yangi qatorga qaytish |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Keyingi varaq, oldingi varaq |
| `Alt+1`...`Alt+9` | Oʻsha raqamli varaq |
| `Ctrl+W` | Varaqni yopish: kanaldan chiqiladi, shaxsiy suhbat unutiladi; holatda oyna yopiladi |

Har bir varaq unda yarim yozilgan narsani saqlaydi. Oynaning *IRC* menyusida *Qoʻshilish...*, *Shaxsiy suhbat ochish...*,
*Taxallus...*, *Band*, *Kanallar roʻyxati*, varaqlar, roʻyxat kursori ostidagi taxallus uchun *Taxallus bilan suhbat* va
*Taxallus Whois*, *Qayta ulanish*, *Uzish* va *Yopish* bor; roʻyxatdagi taxallusda `Enter` u bilan shaxsiy suhbat ochadi.
Ulangan oynani yopishdan oldin soʻraladi, keyin chiqish xabari bilan tarmoqdan chiqiladi.

`/` bilan boshlanmagan qator varaqda aytiladi. Bu buyruqlar mijozning oʻziniki; boshqa har qanday buyruq serverga
yozilganicha yuboriladi (`/knock #channel` bu `KNOCK #channel`), `//text` esa matnni qiya chiziq bilan birga aytadi.

| Buyruq | Nima qiladi |
|---|---|
| `/join #channel [key]` | Kanalga qoʻshilish (`#` ni tushirib qoldirish mumkin); bir nechtasi vergul bilan |
| `/part [#channel] [reason]` | Kanaldan chiqish |
| `/msg nick text`, `/query nick [text]` | Biror narsani shaxsan aytish; `/query` uning varagʻini ochadi |
| `/me text` | Harakat: *\* me qoʻl silkitadi* |
| `/notice target text`, `/ctcp nick command` | Bildirishnoma, CTCP soʻrovi (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Taxallusni oʻzgartirish |
| `/topic [text]` | Kanal mavzusini koʻrsatish yoki oʻrnatish |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Haydash, taqiqlash (taxallus `nick!*@*` qilinadi), ikkalasi |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | `@` va `+` berish yoki olish |
| `/mode [target] modes`, `/invite nick [#channel]` | Rejimlar; taklif |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kim kimligi; kanalda kim borligi; serverning kanallari |
| `/away [text]`, `/back` | Xabar bilan band, va qaytish |
| `/dcc send nick [file]`, `/dcc chat nick` | Fayl yuborish, suhbat taklif qilish (quyidagi *DCC* ga qarang) |
| `/clear`, `/close` | Varaqni tozalash (shu yerda, jurnalini emas); uni yopish |
| `/quit [reason]` | Tarmoqdan chiqish; oyna qoladi |
| `/raw line` | Serverga qatorni oʻz holicha yuborish |

Boshqalar yuborgan qalin yozuv va ranglar mIRC koʻrsatgandek koʻrsatiladi (*mIRC ranglarini koʻrsatish* sozlamasi ularni
oʻchiradi). Ularni yuborish uchun qalin uchun `%B`, rang uchun `%C` va rang raqamini (`%C4red`), kursiv uchun `%I`, tagiga
chizish uchun `%U`, teskari rang uchun `%R`, hammasini tugatish uchun `%O`, foiz belgisi uchun `%%` yozing: `Ctrl+B` va
`Ctrl+K` — Navigator ning oʻz tugmalari.

Taxallusni yoki *Ajratiladigan soʻzlar* dan birini tilga olgan qator — ajratish: u shunday boʻyaladi, varagʻi belgilanadi,
terminal qoʻngʻirogʻi chalinadi, terminal oldinda boʻlmaganda esa ish stoli bildirishnomasi buni aytadi. Shaxsiy xabar ham
ajratish hisoblanadi.

## Tarmoqlar

*Tarmoqlar...* saqlangan tarmoqlarni roʻyxat qiladi, ular plaginning maʼlumotlar jildidagi
(`~/.local/share/navigator/plugin-data/irc/`) `networks.toml` da saqlanadi. *Qoʻshish...* va *Tahrir...* bitta tarmoqni
ochadi:

- *Serverlar*: navbat bilan sinab koʻriladi, oralarida vergul, *Ulanish...* qabul qiladigandek yoziladi.
- *Taxallus* va *Zaxira taxalluslar*: olinadigan taxallus, va u band boʻlganda sinab koʻriladiganlar (keyin taxallusga
  `_` qoʻshiladi). Boʻsh qoldirilsa, taxallus *Taxallus* sozlamasidagi boʻladi.
- *Foydalanuvchi nomi*, *Haqiqiy ism*: `WHOIS` koʻrsatadigan narsa.
- *SASL*: biror narsaga qoʻshilishdan oldin tarmoq xizmatlariga kirish -- *PLAIN* *Hisob* (aks holda taxallus) va uning
  paroli bilan, yoki *EXTERNAL* mijozning *Sertifikat* i bilan (kaliti bilan birga PEM fayl, uni TLS ham taqdim etadi).
- *Server*, *SASL* va *NickServ* parollari: ish stolining kalitlar omborida saqlanadi, hech qachon faylda emas. Kalitlar
  ombori boʻlmasa, hech narsa saqlanmaydi, SASL va NickServ parollari esa tarmoqqa ulanishda soʻraladi.
- *Avtoqoʻshilish*: ulangandan keyin qoʻshiladigan kanallar, oralarida vergul; kalitli kanal uchun `#channel key`.
- *Buyruqlar*: ulangandan keyin, qoʻshilishdan oldin yoziladi: `/mode me +x; /msg HostServ ON`, oralarida `;`.
- *NickServ-da tasdiqlanish*: ulangandan keyin NickServ ga `IDENTIFY` yuboriladi, SASL siz tarmoq uchun.
- *Ishga tushganda ulanish*: Navigator ishga tushganda ulaniladi (*Ishga tushganda ulanish* sozlamasi yoqilgan boʻlsa).

Uzilgan ulanish qayta oʻrnatiladi, har safar uzayib boruvchi kutishdan keyin, qoʻshilgan kanallarga qayta qoʻshiladi. Ikki
daqiqa jim turgan serverdan u bor-yoʻqligi soʻraladi; yana ikki daqiqa jim tursa, undan chiqib, qayta ulaniladi. Yuboriladigan
narsa server surʼatida ketadi, shuning uchun uzun qoʻyilgan matn flud deb hisoblanmaydi.

*Parametrlar > Ish stolini saqlash* har bir tarmoqning oynasi va varaqlarini saqlaydi: ish stolini yuklash qayta ulanadi va
kanallarga qayta qoʻshiladi.

## Jurnallar

Har bir varaqning qatorlari plaginning maʼlumotlar jildidagi `logs/NETWORK/TAB/YYYY-MM-DD.log` ga oddiy matn sifatida,
har qator alohida yoziladi -- `12:00:05 <ada> morning all` --, uni `F3` koʻrsatadi. Varaq qayta ochilganda, uning oxirgi
qatorlari jurnallaridan qayta oʻqiladi, *Jurnaldan qatorlar* qatori ustida. *Har varaq jurnali* jurnallarni oʻchiradi.

## DCC

DCC fayllarni va suhbatlarni ikki mijoz oʻrtasida bevosita, serversiz yuboradi.

- Taklif qilingan fayl haqida uning nomi va hajmi bilan soʻraladi. Qabul qilinsa, u *Yuklab olish jildi* ga tushadi --
  aks holda ish stolining yuklab olish jildiga, aks holda plaginning maʼlumotlar jildidagi `downloads` ga --, oʻsha nomli
  fayl allaqachon boʻlsa, oʻz nomi bilan; u yerda oʻsha nomli qisqaroq fayl boʻlsa, uning qolgan qismi soʻraladi.
- `/dcc send nick file`, yoki panelning oʻng tugma menyusida faylda *IRC DCC orqali yuborish...*, fayl taklif qiladi;
  yolgʻiz `/dcc send nick` qaysini deb soʻraydi, avval panel kursori ostidagi faylni taklif qilib.
- `/dcc chat nick`, yoki taklif qilingan va qabul qilingan suhbat, `=nick` nomli varaq ochadi, u yerda yozilganlar
  toʻgʻridan-toʻgʻri unga boradi.
- *Uzatmalar* har bir uzatmani roʻyxat qiladi: olingan (`<-`) yoki yuborilgan (`->`), qanchasi, qanchalik tez, yoki qanday
  tugagani. `Del` kursor ostidagisini bekor qiladi.

Router ortida boʻlsa, boshqa mijoz bunga yetib kelishi kerak: *DCC portlari* (`5000-5010`) ni sozlang va ularni shu
kompyuterga yoʻnaltiring, *DCC manzili* ga esa tashqaridan koʻrinadigan manzilni yozing.

## Sozlamalar

*Parametrlar > Sozlamalar > IRC mijoz* ichida standart *Taxallus* va *Haqiqiy ism*, *Chiqish xabari*, *Ajratiladigan
soʻzlar* (oralarida vergul), har bir qator vaqti qanday koʻrsatilishi (*Vaqt formati*, masalan `%H:%M`; koʻrsatmaslik
uchun boʻsh), har bir varaq nechta qator saqlashi, va almashtirgichlar bor: *mIRC ranglarini koʻrsatish*, *Ajratishda
ovoz*, *Ajratishda bildirish*, *Har varaq jurnali* va *Ishga tushganda ulanish*; hamda DCC ning *Yuklab olish jildi*,
*DCC portlari* va *DCC manzili*.
