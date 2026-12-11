# IRC müştərisi

![IRC şəbəkəsinin pəncərəsi: vəziyyəti, hər kanal və hər şəxsi söhbət üçün bir tab, kanalın sətirləri və yanında üzvləri, və yazı sətri](shots/irc-channel.svg)

IRC müştərisi IRC-də mIRC kimi danışır: hər şəbəkə üçün bir pəncərə, içində şəbəkənin vəziyyəti üçün bir tab və hər
kanal və hər şəxsi danışıq (*şəxsi söhbət*) üçün bir tab. Kanalın üzvləri sətirlərinin yanında sadalanır, aşağıdakı
sətirdə yazılan isə göstərilən tabda deyilir, `/command` olduqda isə icra olunur. *Utilitlər > Plaginlər > IRC
müştərisi* menyusunda bunlar var:

| Element | Nə edir |
|---|---|
| *Qoşul...* | Saxlanan şəbəkə və ya yazılan server (`irc.example.net`, `irc.example.net:6667`, `irc.example.net:+6697`), götürüləcək ləqəblə |
| *Şəbəkələr...* | Saxlanan şəbəkələr: serverləri, ləqəbləri, parolları və girdikləri kanallar |
| *Ötürmələr* | DCC ilə alınan və göndərilən fayllar, hər birinin nə qədər irəlilədiyi və ya necə bitdiyi |

Artıq açıq olan şəbəkə yenidən açılmır, önə gətirilir. Portsuz yazılan serverə 6697-də TLS ilə qoşulur; portun
qarşısındakı `+` həmin portda TLS istəyir, 6697 və 7000-də isə həmişə var.

## IRC pəncərəsi

Tablar ən üst sətirdədir: əvvəl şəbəkənin vəziyyəti, sonra kanallar və şəxsi söhbətlər, açıldıqları sıra ilə.
İçində yeni bir şey olan tab işarələnir; müştərinin artıq içində olmadığı kanal mötərizədə göstərilir. Tabların
altındakı sətir kanalın mövzusudur, vəziyyət tabında isə server və onun gecikməsi.

| Düymə | Nə edir |
|---|---|
| `Enter` | Yazılanı deyir və ya `/command` əmrini icra edir |
| `Up`, `Down` | Bu tabda əvvəllər yazılanlar |
| `Tab` | Kursordan əvvəlki sözü tamamlayır: ləqəb (sonuncu danışanlar əvvəl; sətrin əvvəlində ardınca `: `), `#channel` və ya `/command`. Yenidən `Tab` növbətini təklif edir |
| `PgUp`, `PgDn` | Sətirləri sürüşdürür; yuxarı sürüşdürüləndə gələnlər sağ aşağıda sayılır |
| `Ctrl+End` | Ən yeni sətrə qayıt |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | Növbəti tab, əvvəlki |
| `Alt+1`...`Alt+9` | Həmin nömrəli tab |
| `Ctrl+W` | Tabı bağlayır: kanaldan çıxılır, şəxsi söhbət unudulur; vəziyyət tabında pəncərə bağlanır |

Hər tab içində yarımçıq yazılanı saxlayır. Pəncərənin *IRC* menyusunda *Kanala gir...*, *Şəxsi söhbət aç...*,
*Ləqəb...*, *Uzaqda*, *Kanal siyahısı*, tablar, siyahının kursorundakı ləqəb üçün *Şəxsi söhbət* və *Whois ləqəb*,
*Yenidən qoşul*, *Ayrıl* və *Bağla* var; siyahıdakı ləqəb üzərində `Enter` onunla şəxsi söhbət açır. Qoşulu pəncərəni
bağlamaq əvvəl soruşur, sonra çıxış mesajı ilə şəbəkədən çıxır.

`/` ilə başlamayan sətir taba deyilir. Aşağıdakı əmrlər müştərinin özününküdür; qalanları serverə yazıldığı kimi
göndərilir (`/knock #channel` — `KNOCK #channel` olur), `//text` isə mətni əyri xətti ilə birlikdə deyir.

| Əmr | Nə edir |
|---|---|
| `/join #channel [key]` | Kanala gir (`#` yazılmaya bilər); vergüllə bir neçəsinə |
| `/part [#channel] [reason]` | Kanaldan çıx |
| `/msg nick text`, `/query nick [text]` | Şəxsi olaraq nəsə de; `/query` onun tabını açır |
| `/me text` | Hərəkət: *\* me əl yelləyir* |
| `/notice target text`, `/ctcp nick command` | Bildiriş, CTCP sorğusu (`VERSION`, `PING`, `TIME`) |
| `/nick newnick` | Ləqəbi dəyiş |
| `/topic [text]` | Kanalın mövzusunu göstər və ya təyin et |
| `/kick nick [reason]`, `/ban nick`, `/kb nick [reason]` | Çıxart, qadağan et (ləqəb `nick!*@*` edilir), hər ikisi |
| `/op`, `/deop`, `/voice`, `/devoice nick...` | `@` və `+` ver və ya al |
| `/mode [target] modes`, `/invite nick [#channel]` | Rejimlər; dəvət |
| `/whois nick`, `/names [#channel]`, `/list [mask]` | Kiminsə kim olduğu; kanalda kimlərin olduğu; serverin kanalları |
| `/away [text]`, `/back` | Mesajla uzaqda, və geri |
| `/dcc send nick [file]`, `/dcc chat nick` | Fayl göndərmək, söhbət təklif etmək (aşağıda *DCC*-yə baxın) |
| `/clear`, `/close` | Tabı boşalt (burada, jurnalını yox); bağla |
| `/quit [reason]` | Şəbəkədən çıx; pəncərə qalır |
| `/raw line` | Serverə sətri olduğu kimi göndər |

Başqalarının göndərdiyi qalın yazı və rənglər mIRC-in göstərdiyi kimi göstərilir (*mIRC rənglərini göstər* parametri
onları söndürür). Göndərmək üçün qalın üçün `%B`, rəng üçün `%C` və rəng nömrəsi (`%C4red`), kursiv üçün `%I`, altdan
xətt üçün `%U`, tərs üçün `%R`, hamısını bitirmək üçün `%O` və faiz işarəsi üçün `%%` yazın: `Ctrl+B` və `Ctrl+K`
Navigator-un öz düymələridir.

Ləqəbi və ya *Vurğu sözləri* parametrindəki sözlərdən birini çəkən sətir vurğudur: belə rənglənir, tabı işarələnir,
terminalın zəngi çalır və terminal öndə olmadıqca masaüstü bildirişi bunu deyir. Şəxsi mesaj da vurğu sayılır.

## Şəbəkələr

*Şəbəkələr...* saxlanan şəbəkələri sadalayır; onlar plaginin verilənlər qovluğundakı `networks.toml` faylındadır
(`~/.local/share/navigator/plugin-data/irc/`). *Əlavə et...* və *Düzəlt...* bir şəbəkəni açır:

- *Serverlər*: növbə ilə sınanır, aralarında vergül, *Qoşul...* qutusunun qəbul etdiyi kimi yazılır.
- *Ləqəb* və *Ehtiyat ləqəblər*: götürülən ləqəb və o tutulu olanda sınananlar (sonra sonuna `_` əlavə olunmuş
  ləqəb). Boş qalarsa, ləqəb *Ləqəb* parametrindəkidir.
- *İstifadəçi adı*, *Həqiqi ad*: `WHOIS` əmrinin göstərdikləri.
- *SASL*: hər hansı yerə girməzdən əvvəl şəbəkənin xidmətlərinə daxil olmaq -- *Hesab* (yoxdursa ləqəb) və onun
  parolu ilə *PLAIN*, və ya müştərinin *Sertifikat* faylı ilə *EXTERNAL* (açarı ilə birlikdə PEM faylı; TLS də onu
  təqdim edir).
- *Server*, *SASL* və *NickServ* parolları: masaüstünün açar dəstəsində saxlanır, heç vaxt faylda yox. Açar dəstəsi
  yoxdursa heç nə saxlanmır, SASL və NickServ parolları isə şəbəkəyə qoşularkən soruşulur.
- *Avtomatik qoşul*: qoşulduqdan sonra girilən kanallar, aralarında vergül; açarlı kanal üçün `#channel key`.
- *Əmrlər*: qoşulduqdan sonra, kanallara girməzdən əvvəl yazılır: `/mode me +x; /msg HostServ ON`, aralarında `;`.
- *NickServ-də tanın*: SASL-siz şəbəkə üçün qoşulduqdan sonra NickServ-ə `IDENTIFY` göndərilir.
- *Başlanğıcda qoşul*: Navigator başlayanda qoşulur (*Başlanğıcda qoşul* parametri açıq olduqda).

Qırılan bağlantı hər dəfə uzanan gözləmədən sonra yenidən qurulur və girilmiş kanallara yenidən girilir. İki dəqiqə
səssiz qalan serverdən orada olub-olmadığı soruşulur; daha iki dəqiqə səssiz qalarsa, tərk edilir və yenidən
qoşulur. Göndərilənlər serverin tempi ilə çıxır, belə ki uzun yapışdırma flood sayılmır.

*Seçimlər > Masaüstünü saxla* hər şəbəkənin pəncərəsini və tablarını saxlayır: masaüstünü yükləmək yenidən qoşulur
və kanallara yenidən girir.

## Jurnallar

Hər tabın sətirləri plaginin verilənlər qovluğunda `logs/NETWORK/TAB/YYYY-MM-DD.log` faylına sadə mətn kimi, hər
sətir bir sətirdə -- `12:00:05 <ada> morning all` -- yazılır; `F3` onu göstərir. Tab yenidən açılanda son sətirləri
jurnallarından geri oxunur, *Jurnaldan sətirlər* sətrinin üstündə. *Hər tabı jurnala yaz* jurnalları söndürür.

## DCC

DCC faylları və söhbətləri serversiz, birbaşa iki müştəri arasında göndərir.

- Təklif olunan fayl adı və ölçüsü ilə soruşulur. Qəbul edilərsə *Yükləmə qovluğu* qovluğuna gedir -- yoxdursa
  masaüstünün yükləmə qovluğuna, o da yoxdursa plaginin verilənlər qovluğundakı `downloads` qovluğuna --; orada eyni
  adlı fayl varsa öz adı ilə; orada həmin adda daha qısa fayl varsa, qalanı istənilir.
- `/dcc send nick file`, və ya panelin sağ klik menyusunda fayl üzərində *IRC DCC ilə göndər...* fayl təklif edir;
  tək `/dcc send nick` hansını soruşur, əvvəlcə panelin kursorundakı faylı təklif edərək.
- `/dcc chat nick`, və ya təklif olunub qəbul edilən söhbət `=nick` adlı tab açır; orada yazılan birbaşa qarşı
  tərəfə gedir.
- *Ötürmələr* hər ötürməni sadalayır: alınan (`<-`) və ya göndərilən (`->`), nə qədəri, nə sürətlə, və ya necə
  bitdiyi. `Del` kursorun altındakını ləğv edir.

Marşrutlaşdırıcının arxasında digər müştəri bu müştəriyə çatmalıdır: *DCC portları* parametrini (`5000-5010`) qurun
və onları bu kompüterə yönləndirin, *DCC ünvanı* parametrini isə xaricdən görünən ünvana təyin edin.

## Parametrlər

*Seçimlər > Parametrlər > IRC müştərisi* səhifəsində standart *Ləqəb* və *Həqiqi ad*, *Çıxış mesajı*, *Vurğu
sözləri* (aralarında vergül), hər sətrin vaxtının necə göstərildiyi (*Zaman formatı*, `%H:%M` kimi; heç göstərməmək
üçün boş), hər tabın neçə sətir saxladığı və açarlar var: *mIRC rənglərini göstər*, *Vurğuda zəng*, *Vurğuda
bildir*, *Hər tabı jurnala yaz* və *Başlanğıcda qoşul*; həmçinin DCC-nin *Yükləmə qovluğu*, *DCC portları* və *DCC
ünvanı*.
