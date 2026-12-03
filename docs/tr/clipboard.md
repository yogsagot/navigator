# Navigator'da kopyalama ve yapıştırma

Bir terminal programında kopyalayıp yapıştırmak göründüğü kadar basit değildir. Navigator'ın kendine ait bir
penceresi yoktur; bu yüzden masaüstünüzün panosuyla grafik bir düzenleyicinin yaptığı gibi doğrudan konuşamaz.
Panoya ulaşmanın iki yolu vardır:

- Bilgisayarınızda kurulu **küçük bir pano aracı** (X11'de `xclip` ya da `xsel`, Wayland'de `wl-clipboard`).
  Navigator metni araca verir, araç da onu panoya koyar. Güvenilir yol budur.
- **Terminaliniz.** Navigator, terminalden metni panoya koymasını ya da panodan geri okumasını isteyebilir. Bazı
  terminaller bunu yapar, bazıları önce size sorar, bazıları da isteği tamamen yok sayar.

Üstelik terminaller bazı tuşları kendilerine ayırır; bu yüzden bir terminalde kopyalayan bir tuş, başka bir
terminalde Navigator'a hiç ulaşmayabilir. Bu kılavuz neyin nerede çalıştığını ve her şeyin sorunsuz çalışması için
nasıl ayar yapacağınızı açıklar.

## Hızlı başlangıç

1. **Bir pano aracı kurun.** Hangi tür masaüstü oturumu kullandığınızı öğrenin:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Ardından ona uygun aracı kurun:

   | Oturum    | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` de `xclip` kadar iyi çalışır; yalnızca birine ihtiyacınız vardır.

2. **Düzenleyicide Ctrl+C, Ctrl+X ve Ctrl+V kullanın.** Bunlar şimdiye kadar denenen her terminalde çalışır.

3. **Ghostty kullanıyorsanız**, şu satırları `~/.config/ghostty/config` (ya da `config.ghostty`) dosyasına ekleyin ve
   Ghostty'yi yeniden başlatın:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Çoğu kişinin ihtiyacı bu kadardır. Kılavuzun geri kalanı bunun ardındaki ayrıntılardır. Navigator'ı ssh üzerinden
bir sunucuda mı çalıştırıyorsunuz? [Uzak sunucuda ssh üzerinden](#uzak-sunucuda-ssh-üzerinden) bölümüne bakın.

## Tuşlar

Tuşlar, Navigator'da nerede olduğunuza bağlıdır.

### Düzenleyicide (F4)

| Yapılacak                                  | Basılacak                           |
|--------------------------------------------|-------------------------------------|
| Kopyala                                    | **Ctrl+C**, Ctrl+Ins ya da Ctrl+Alt+C  |
| Kes                                        | **Ctrl+X**, Shift+Del ya da Ctrl+Alt+X |
| Yapıştır                                   | **Ctrl+V**, Shift+Ins ya da Ctrl+Alt+V |
| İşaretli bloğu kopyalamadan sil            | Ctrl+Del                            |

Dördü de **Editör** menüsünün en üstünde de bulunur (bir düzenleyici etkinken menü çubuğunda).

Kopyalama ve kesme işaretli blok üzerinde çalışır. Blok işaretlemek için imleci hareket ettirirken Shift'i basılı
tutun ya da fareyle sürükleyin.

Üç tuş takımı vardır, çünkü tek bir takım her yerde çalışmaz:

- **Ctrl+Ins / Shift+Del / Shift+Ins** özgün DOS Navigator tuşlarıdır. Bazı terminaller Ctrl+Ins ve Shift+Ins'i
  kendilerine ayırır (bkz. [Terminal notları](#terminal-notları)).
- **Ctrl+C / Ctrl+X / Ctrl+V** diğer tüm programların kullandığı tuşlardır.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V**, terminaliniz ya da masaüstünüz diğer ikisini alırsa diye yedek bir
  takımdır.

> **DOS Navigator'dan mı geliyorsunuz?** Onun düzenleyicisi Ctrl+C, Ctrl+X ve Ctrl+V'yi sayfa aşağı, imleç aşağı ve
> ekleme/üzerine yazma geçişi için kullanırdı (WordStar tuşları). Navigator bunları pano için kullanır. PgDn, Down
> ve Ins bu işleri hâlâ yapar. Diğer WordStar tuşları (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S vb.) de varsayılan olarak
> atanmamıştır; geri almak için *Seçenekler > Yapılandırma > Tuş atamaları > Yükle* ile `keybindings_wordstar.ini`
> dosyasını, DN'in Ctrl+C/X/V'sini de istiyorsanız `keybindings_dn151.ini` dosyasını yükleyin.

### İletişim kutularının giriş satırlarında ve komut satırında

| Yapılacak | Basılacak                                                                                            |
|-----------|------------------------------------------------------------------------------------------------------|
| Kopyala   | Ctrl+Ins: seçimi, hiçbir şey seçili değilse satırın tamamını kopyalar. Ctrl+C bir seçimi kopyalar.   |
| Kes       | Shift+Del                                                                                            |
| Yapıştır  | Shift+Ins ya da Ctrl+V                                                                               |

Bir satırda metin seçmek için Shift'i basılı tutup imleci hareket ettirin ya da fareyle sürükleyin.

Panellerin altındaki komut satırında **Ctrl+E ve Ctrl+X komut geçmişinde geri ve ileri gider**; bu yüzden orada
Ctrl+X kesmez.

### Konsolda (Ctrl+O)

Metni fareyle sürükleyerek seçin ya da bir sözcüğe çift tıklayın. Ardından:

| Yapılacak | Basılacak                                                                         |
|-----------|-----------------------------------------------------------------------------------|
| Kopyala   | Ctrl+Ins ya da hiçbir program çalışmıyorken Ctrl+C                                |
| Yapıştır  | Terminalinizin kendi yapıştırma tuşu (genellikle Ctrl+Shift+V) ya da orta tıklama |

Konsolda bir program çalışırken Ctrl+C, beklendiği gibi o programa gider (genellikle onu durdurmak için).
Yapıştırdığınız metin de çalışan programa gider.

### Kopyalamanın diğer yolları

- **Hesap makinesi**: *Kopyala* düğmesi (*Klasik*) ve *Hesap > Kopyala* (her görünümde) sonucu panoya koyar.
- **Ekran yakalayıcı** (Alt+Shift+Ins): alanı oklarla ve Shift+oklarla taşıyıp boyutlandırın, sonra ekranın o
  bölümünü metin olarak kopyalamak için Enter'a basın -- ya da alanı fareyle sürükleyerek çizin; bıraktığınızda
  kopyalanır. Esc ya da sağ tıklama kopyalamadan çıkar.
- **Sütun toplamı** (düzenleyicide Alt+Ins, dikey bloklar açıkken): işaretli sütundaki sayıları toplar ve toplamı
  panoya koyar.

## Fare ve birincil seçim

Linux'ta aslında iki pano vardır:

- Kopyalamanın doldurduğu ve yapıştırmanın okuduğu **pano**;
- yalnızca metin seçilerek dolan ve farenin orta düğmesiyle yapıştırılan **birincil seçim**.

Navigator da aynı geleneği izler. Düzenleyicide, konsolda ya da bir giriş satırında metnin üzerinde sürüklediğinizde
o metin birincil seçim olur ve **orta tıklama** birincil seçimi yapıştırır. **Çift tıklama** bir sözcüğü seçer.

Navigator fareyi kendisi kullandığı için, Navigator çalışırken terminalinizin kendi fare seçimine ulaşılamaz. Yine
de kullanmak için (metni terminalin yöntemiyle seçmek ya da sağ tıklama menüsüne ulaşmak için) sürüklerken ya da
tıklarken **Shift'i basılı tutun**. Bu çoğu terminalde çalışır.

## Terminalinizin kendi yapıştırması

Terminalinizin kendi yapıştırma tuşu (genellikle **Ctrl+Shift+V**) ve menüsünde bir Paste öğesi vardır. Bu
yapıştırmayı terminal yapar: masaüstünün panosunu, sanki siz yazmışsınız gibi Navigator'a yazar. Navigator'ın
ayarları ne olursa olsun ve bir pano aracı kurulu olsun ya da olmasın çalışır.

Bu yüzden başka bir programda kopyalanan metni yapıştırmak sorunsuz çalışırken Navigator'dan *dışarı* kopyalamak
çalışmayabilir: birinci yön terminalin işidir, ikincisi Navigator'ın.

## "Sistem panosunu kullan" ayarı

**Seçenekler > Yapılandırma > Sistem ayarları > Sistem panosunu kullan**

- **Açık** (varsayılan): Kopyalama metni masaüstünüzün panosuna koyar, böylece diğer programlar onu yapıştırabilir;
  yapıştırma da masaüstünün panosunu okur.
- **Kapalı**: Navigator, DOS Navigator'ın yaptığı gibi kendine ait özel bir pano tutar. Kopyaladığınız hiçbir şey
  Navigator'dan dışarı çıkmaz. Terminalinizin kendi yapıştırması (Ctrl+Shift+V) masaüstünün panosunda ne varsa onu
  yine getirir.

Bu ayar nasıl olursa olsun Navigator, kopyaladığınız son şeyin bir kopyasını her zaman kendisi de saklar.

## Terminal notları

Bazı terminaller, Navigator onları görmeden önce bazı tuşları kendilerine ayırır; bir programın panoyu kullanmasına
izin verip vermemeleri de farklıdır.

| Terminal                                  | Kendine ayırdığı                              | Navigator'ın panoyu kullanmasına izin | Ne yapmalı                               |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Kopyalama: evet. Yapıştırma: önce size sorar | Tuşların atamasını kaldırın (aşağıda)    |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (değiştirilemez)          | Hayır                            | Bir pano aracı kurun; Ctrl+C/X/V kullanın |
| **PyCharm ve diğer JetBrains terminalleri** | –                                           | Hayır                            | Bir pano aracı kurun                     |

### Ghostty

Ghostty varsayılan olarak kendi seçimini kopyalamak için **Ctrl+Ins**'i, birincil seçimi yapıştırmak için
**Shift+Ins**'i kullanır; bu yüzden bu tuşlar Navigator'a hiç ulaşmaz. Ayrıca kaydırmak için Shift+PgUp,
Shift+PgDn, Shift+Home ve Shift+End'i kullanır; düzenleyicinin metin işaretlemek için bunlara ihtiyacı vardır.
Şunu Ghostty'nin yapılandırma dosyasına ekleyin ve Ghostty'yi yeniden başlatın (tüm pencereleri kapatın; yeni bir
sekme yetmez):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Ghostty'nin kendisinde yine Ctrl+Shift+C ve Ctrl+Shift+V ile kopyalayıp yapıştırabilirsiniz.

Ghostty, bir programın panoyu *okumasından* önce izin ister. Hiçbir pano aracı kurulu değilse Navigator yanıtınızı
beklemez ve onun yerine kendi son kopyasını yapıştırır. Navigator'ın panoyu sormadan okumasına izin vermek için
şunu ekleyin:

```
clipboard-read = allow
```

Ghostty'nin hangi tuşları atadığını görmek için `ghostty +list-keybinds --default` komutunu çalıştırın.

### xfce4-terminal, GNOME Terminal, Tilix

Bu terminallerin hepsi aynı kitaplık (VTE) üzerine kuruludur; bu kitaplık **Ctrl+Ins** (kopyalama) ve **Shift+Ins**
(birincil seçimi yapıştırma) tuşlarını kendisi işler. Bu tuşları geri vermenin bir ayarı yoktur; bu yüzden onların
yerine **Ctrl+C / Ctrl+X / Ctrl+V** (ya da Ctrl+Alt+C / X / V) kullanın.

Ayrıca bir programın panoyu kullanma isteklerini yok sayarlar; bu yüzden Navigator'dan dışarı kopyalamak için
**bir pano aracı gereklidir**.

**xfce4-terminal**'de ayrıca *Edit > Preferences > Advanced* bölümünü açın ve **Disable all menu access keys** ile
**Disable menu shortcut key** seçeneklerini açın. Aksi takdirde terminal, Navigator'ın kullandığı Alt+E, Alt+F,
Alt+V, Alt+T, Alt+B, Alt+H ve F10 tuşlarında kendi menülerini açar. Bunun panoyla ilgisi yoktur, ama karşılaşacağınız
bir sonraki şey budur.

### PyCharm ve diğer JetBrains IDE'leri

Yerleşik terminal, bir programın panoyu kullanma isteklerini yok sayar; bu yüzden bir pano aracı kurun. *Sistem
panosunu kullan* kapalıyken Navigator içinde kopyalama ve yapıştırma araç olmadan da çalışır.

## Pano aracı olmadan

Navigator, kurulu bir pano aracı olmadan da çalışır:

- **Navigator içinde** kopyalama ve yapıştırma çalışır. Masaüstünün panosu okunamadığında Navigator kendi son
  kopyasını yapıştırır. Bu ilk kez olduğunda bir ileti, bir pano aracı kurmanızı önerir.
- **Navigator'dan dışarıya**, diğer programlara kopyalamak yalnızca terminaliniz isteği kabul ederse çalışır
  (Ghostty kabul eder; xfce4-terminal, GNOME Terminal ve PyCharm etmez).
- Diğer programlardan **Navigator'a** yapıştırmak, terminalinizin kendi yapıştırma tuşuyla (Ctrl+Shift+V) her zaman
  çalışır.

İşin püf noktası şudur: Navigator'ın yapıştırması bu durumda, o arada başka bir programda kopyaladığınızı değil,
*Navigator'da en son kopyaladığınızı* yapıştırabilir.

## Uzak sunucuda ssh üzerinden

Navigator'ı başka bir makinede ssh üzerinden çalıştırdığınızda Navigator *orada* çalışır, ama istediğiniz pano
*sizin* bilgisayarınızdadır. Sunucudaki bir pano aracı tek başına yardımcı olamaz: sunucunun masaüstü yoktur, bu
yüzden oradaki `xclip`'in metni koyacak bir yeri yoktur. Bu açığı kapatmanın üç yolu vardır ve birden fazlasını
kullanabilirsiniz.

**Navigator içinde kopyalama ve yapıştırma**, ne kurarsanız kurun **her zaman çalışır**. Bilgisayarınızdaki panoya
ulaşılamadığında Navigator kendi son kopyasını yapıştırır.

### İçeri yapıştırma: terminalinizin yapıştırma tuşu

Terminalinizin kendi yapıştırması (genellikle **Ctrl+Shift+V** ya da menüsü) yerel panonuzu ssh oturumuna yazar.
Hiçbir kurulum gerektirmez ve bilgisayarınızdan metin getirmenin en hızlı yoludur, çünkü onu almak için hiçbir şeyin
geri gitmesi gerekmez. Navigator'ın kendi yapıştırma tuşları yalnızca Navigator içinde kopyaladığınız metin için
gereklidir.

### Dışarı kopyalama: terminaliniz (OSC 52)

Navigator, OSC 52 adlı bir terminal özelliğini kullanarak yerel terminalinizden kopyalanan metni panonuza koymasını
ister. İstek, diğer tüm çıktılar gibi ssh bağlantısı üzerinden gelir; bu yüzden sunucuda hiçbir şey gerektirmez.
Çalışıp çalışmadığı **yerel** terminalinize bağlıdır:

| Terminal                                  | Dışarı kopyalama                                 |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Çalışır                                          |
| kitty                                     | Çalışır (`clipboard_control`, varsayılan olarak olduğu gibi `write-clipboard`'a izin vermelidir) |
| Alacritty                                 | Çalışır (`[terminal]` içindeki `osc52`, `Disabled` olmamalıdır) |
| xfce4-terminal, GNOME Terminal, Tilix     | Desteklenmez; X11 yönlendirmesi kullanın (aşağıda) |
| PyCharm ve diğer JetBrains terminalleri   | Desteklenmez                                     |

Terminalinizi Navigator olmadan denemek için bunu sunucuda çalıştırın, sonra bilgisayarınızda yapıştırın:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

`hello` gelirse Navigator'dan dışarı kopyalama da çalışır. Gelmezse terminaliniz OSC 52'yi yok sayıyordur.

OSC 52 panoyu *okuyabilir* de, ama çoğu terminal bunu reddeder ya da önce size sorar; bu yüzden içeri yapıştırmak
için terminalin yapıştırma tuşunu kullanın.

### İki yön birden: X11 yönlendirmesi

ssh, X11 bağlantılarını sunucudan bilgisayarınıza geri taşıyabilir. Sunucu böylece masaüstünüze çıkan bir
`DISPLAY` elde eder ve Navigator'ın sunucudaki pano aracı, terminaliniz neyi desteklerse desteklesin, hem kopyalama
hem yapıştırma için **sizin** panonuza ulaşır.

Gerekenler:

- **Bilgisayarınızda**: bir X sunucusu. Her X11 masaüstünde vardır; Wayland'de bu işi XWayland görür ve panoyu
  Wayland programlarıyla paylaşır.
- **Sunucuda**: `xclip` (ya da `xsel`) ve `xauth` (`sudo apt install xclip xauth` ya da `sudo dnf install xclip
  xorg-x11-xauth`), ayrıca `/etc/ssh/sshd_config` içinde `X11Forwarding yes`; çoğu dağıtım bunu zaten ayarlar.
  `sudo sshd -T | grep -i x11forwarding` ile kontrol edin.

Sonra **`-Y`** ile bağlanın:

```sh
ssh -Y user@server
```

İlk seferde `/usr/bin/xauth: file /home/user/.Xauthority does not exist` iletisini görebilirsiniz. Bu zararsızdır:
`xauth` dosyayı oluşturur ve ileti bir daha çıkmaz. Çalıştığını kontrol etmek için:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Navigator'ı aynı oturumdan, *Sistem panosunu kullan* açıkken başlatın. O sunucuya her bağlandığınızda X11'i
yönlendirmek için bilgisayarınızdaki `~/.ssh/config` dosyasına şunu ekleyin:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Bilinmesi gerekenler:

- **Güvenlik.** `-Y`, X oturumunuz konusunda sunucuya güvenir: bağlıyken oradaki bir program ya da orada root olan
  herhangi biri tuş vuruşlarınızı, ekranınızı ve panonuzu okuyabilir. Bunu yalnızca güvendiğiniz sunucularla
  kullanın. Düz `-X` sunucuyu kısıtlar, ama bu kısıtlama `xclip`'in panonuzu okumasını da engelleyebilir; bu yüzden
  yapıştırma çalışmayabilir.
- **Yapıştırmada kısa bir gecikme olur.** Navigator'daki her yapıştırma sunucuda `xclip`'i başlatır; o da panonuzu
  ağ üzerinden getirir. İnternet üzerinden birkaç yüz milisaniye normaldir. Terminalinizin yapıştırma tuşu bu gidiş
  dönüşten kaçınır. Getirme 2 saniyeden uzun sürerse Navigator vazgeçer ve kendi son kopyasını yapıştırır.
- **Bağlantıyı kestiğinizde bir kopya kaybolabilir.** `xclip` kopyalanan metni sunucudan sunmaya devam eder; bu
  yüzden sonradan gerekecekse oturumu kapatmadan önce onu bilgisayarınızda bir yere yapıştırın.

### tmux ya da screen içinde

**tmux** içinde, `~/.tmux.conf` dosyasına şunu ekleyerek tmux'un OSC 52 kopyalama isteklerini terminalinize
iletmesini sağlayın:

```
set -g set-clipboard on
```

X11 yönlendirmesi, tmux oturumu yönlendirmeli bir ssh oturumundan başlatıldığı sürece tmux içinde çalışır. Daha önce
oluşturulmuş ya da yeni bir bağlantıdan yeniden bağlanılmış bir oturum eski `DISPLAY`'i korur. Orada yeni değerle
`export DISPLAY=...` çalıştırın ya da Navigator'ı yeni bir tmux penceresinde başlatın.

Bir terminal kopyaladığınızda anlamsız karakterler basıyorsa, Navigator'ı `NAVKIT_CLIPBOARD=off nav` ile başlatarak
terminal yolunu kapatabilirsiniz.

## Sorun giderme

**Kopyalama hiçbir şey yapmıyor ya da metin diğer programlara ulaşmıyor.**
Hiçbir pano aracı kurulu değil ve terminaliniz Navigator'ın isteğini yok sayıyor. `xclip` ya da `wl-clipboard`
kurun (bkz. [Hızlı başlangıç](#hızlı-başlangıç)).

**Yapıştırma, başka bir programda az önce kopyaladığımı değil, eski metni yapıştırıyor.**
Navigator masaüstünün panosunu okuyamadı ve kendi son kopyasını kullandı. Bir pano aracı kurun. Ghostty'de
`clipboard-read = allow` da ayarlayabilirsiniz. O zamana kadar terminalinizin yapıştırma tuşunu (Ctrl+Shift+V)
kullanın.

**Shift+Ins, Ctrl+V'den farklı bir şey yapıştırıyor.**
Terminaliniz Shift+Ins'i yakaladı ve pano yerine *birincil seçimi* (herhangi bir yerde en son vurguladığınız metni)
yapıştırdı. Ghostty'de yukarıda gösterildiği gibi atamasını kaldırın. xfce4-terminal ve GNOME Terminal'de Ctrl+V
kullanın.

**Bir tuş hiçbir şey yapmıyor.**
Muhtemelen terminaliniz ya da masaüstünüz o tuşu kendine ayırıyor. Navigator'ın kaynak kodu kopyasından gerçekte
neyin geldiğini görebilirsiniz:

```sh
./venv/bin/python tools/keyprobe.py
```

Tuşa basın. Hiçbir şey yazılmazsa terminal onu kendine almıştır. Çıkmak için `q`'ya iki kez basın. Yukarıda
listelenen diğer tuşlardan birini kullanın ya da kendi tuşunuzu atayın (sonraki bölüm).

**ssh üzerinden kopyalanan metin bilgisayarıma hiç ulaşmıyor.**
Sunucunun masaüstü yok ve yerel terminaliniz OSC 52'yi yok sayıyor. X11 yönlendirmesi (`ssh -Y`) ya da OSC 52'yi
destekleyen bir terminal kullanın; bkz. [Uzak sunucuda ssh üzerinden](#uzak-sunucuda-ssh-üzerinden).

**ssh üzerinden yapıştırma biraz zaman alıyor.**
X11 yönlendirmesiyle her yapıştırma panonuzu ağ üzerinden getirir. Bilgisayarınızdaki metin için terminalinizin
yapıştırma tuşunu (Ctrl+Shift+V) kullanın; gidiş dönüşe ihtiyaç duymaz.

**Bir terminalde çalışıyor, diğerinde çalışmıyor.**
Bu beklenen bir durumdur. O terminali [Terminal notları](#terminal-notları) bölümünde kontrol edin.

## Tuşları değiştirme

Her tuşu **Seçenekler > Yapılandırma > Tuş atamaları** içinde ya da `~/.config/navigator/keybindings.ini` dosyasında
değiştirebilirsiniz. Bir komutun virgülle ayrılmış birkaç tuşu olabilir:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Aynı yerde bir tuş yalnızca bir komuta ait olabilir. Düzenleyicide Ctrl+C'yi başka bir şeye vermek için önce onu
`clipboard_copy`'den alın.

Navigator dosyayı ilk başladığında tüm varsayılanlarıyla yazar ve orada yazılanı korur. Dosyanız varsayılanlardaki
bir değişiklikten eskiyse eski tuşlarınızı korur. Yenilerini almak için Tuş atamaları iletişim kutusunda komutu
seçin ve **Varsayılan**'a basın.
