# Navigator-də köçürmə və yapışdırma

Terminal proqramının içində köçürmək və yapışdırmaq göründüyündən daha mürəkkəbdir. Navigator-in öz pəncərəsi
yoxdur, ona görə qrafik redaktor kimi masaüstünüzün mübadilə buferi ilə birbaşa danışa bilmir. Ona çatmağın iki yolu
var:

- **Kiçik mübadilə buferi aləti**, kompüterinizdə quraşdırılır (X11-də `xclip` və ya `xsel`, Wayland-də
  `wl-clipboard`). Navigator mətni alətə verir, alət də onu mübadilə buferinə qoyur. Etibarlı yol budur.
- **Terminalınız.** Navigator terminaldan mətni mübadilə buferinə qoymağı və ya oradan oxumağı xahiş edə bilər.
  Bəzi terminallar bunu edir, bəziləri əvvəlcə sizdən soruşur, bəziləri isə xahişi tamamilə yox sayır.

Bundan əlavə, terminallar bəzi düymələri özləri üçün saxlayır, ona görə bir terminalda köçürən düymə başqasında
Navigator-ə heç çatmaya bilər. Bu bələdçi harada nəyin işlədiyini və hər şeyin sadəcə işləməsi üçün necə
qurulacağını izah edir.

## Tez başlanğıc

1. **Mübadilə buferi aləti quraşdırın.** Hansı növ masaüstü sessiyası işlətdiyinizi öyrənin:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Sonra ona uyğun aləti quraşdırın:

   | Sessiya   | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` da `xclip` kimi işləyir; yalnız birinə ehtiyacınız var.

2. **Redaktorda Ctrl+C, Ctrl+X və Ctrl+V işlədin.** İndiyə qədər sınanmış bütün terminallarda işləyir.

3. **Ghostty işlədirsinizsə**, bu sətirləri `~/.config/ghostty/config` (və ya `config.ghostty`) faylına əlavə edin
   və Ghostty-ni yenidən başladın:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Çoxlarına lazım olan budur. Bələdçinin qalanı bunun təfərrüatıdır. Navigator-i serverdə ssh ilə işlədirsiniz? Bax:
[Uzaq serverdə ssh ilə](#uzaq-serverdə-ssh-ilə).

## Düymələr

Düymələr Navigator-də harada olmağınızdan asılıdır.

### Redaktorda (F4)

| Məqsəd                                     | Basın                               |
|--------------------------------------------|-------------------------------------|
| Köçürmək                                   | **Ctrl+C**, Ctrl+Ins və ya Ctrl+Alt+C |
| Kəsmək                                     | **Ctrl+X**, Shift+Del və ya Ctrl+Alt+X |
| Yapışdırmaq                                | **Ctrl+V**, Shift+Ins və ya Ctrl+Alt+V |
| İşarələnmiş bloku köçürmədən silmək        | Ctrl+Del                            |

Dördü də **Redaktor** menyusunun yuxarısındadır (redaktor aktiv olanda menyu zolağında).

Köçürmə və kəsmə işarələnmiş blok üzərində işləyir. Bloku işarələmək üçün kursoru hərəkət etdirərkən Shift
düyməsini basılı saxlayın və ya siçanla sürüşdürün.

Üç düymə dəsti ona görə var ki, heç bir dəst hər yerdə işləmir:

- **Ctrl+Ins / Shift+Del / Shift+Ins** DOS Navigator-in orijinal düymələridir. Bəzi terminallar Ctrl+Ins və
  Shift+Ins düymələrini özləri üçün saxlayır (bax: [Terminal qeydləri](#terminal-qeydləri)).
- **Ctrl+C / Ctrl+X / Ctrl+V** hər digər proqramın işlətdiyi düymələrdir.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** ehtiyat dəstdir, terminalınız və ya masaüstünüz o birilərini tutursa.

> **DOS Navigator-dən gəlirsiniz?** Onun redaktoru Ctrl+C, Ctrl+X və Ctrl+V düymələrini Page Down, kursoru aşağı və
> əlavə/üstündən yazma keçidi üçün işlədirdi (WordStar düymələri). Navigator onları mübadilə buferi üçün işlədir.
> PgDn, Down və Ins həmin işləri yenə görür. Digər WordStar düymələri (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S və s.)
> də defolt olaraq təyin edilməyib; onları geri qaytarmaq üçün *Seçimlər > Konfiqurasiya > Düymə təyinatları >
> Yüklə* ilə `keybindings_wordstar.ini` faylını yükləyin, DN-in Ctrl+C/X/V düymələrini də almaq üçün isə
> `keybindings_dn151.ini` faylını.

### Dialoq daxiletmə sətirlərində və əmr sətrində

| Məqsəd  | Basın                                                                                                |
|---------|------------------------------------------------------------------------------------------------------|
| Köçürmək | Ctrl+Ins: seçməni, seçmə yoxdursa bütün sətri köçürür. Ctrl+C seçməni köçürür. |
| Kəsmək  | Shift+Del                                                                                            |
| Yapışdırmaq | Shift+Ins və ya Ctrl+V                                                                           |

Sətirdə mətni seçmək üçün Shift düyməsini basılı saxlayıb kursoru hərəkət etdirin və ya siçanla sürüşdürün.

Panellərin altındakı əmr sətrində **Ctrl+E və Ctrl+X əmr tarixçəsində geri və irəli gedir**, ona görə orada
Ctrl+X kəsmir.

### Konsolda (Ctrl+O)

Mətni siçanla sürüşdürərək seçin və ya sözə cüt klik edin. Sonra:

| Məqsəd  | Basın                                                                   |
|---------|-------------------------------------------------------------------------|
| Köçürmək | Ctrl+Ins və ya heç bir proqram işləmirsə Ctrl+C                         |
| Yapışdırmaq | Terminalınızın öz yapışdırma düyməsi (adətən Ctrl+Shift+V) və ya orta klik |

Konsolda proqram işləyərkən Ctrl+C gözlədiyiniz kimi həmin proqrama gedir (adətən onu dayandırmaq üçün).
Yapışdırdığınız mətn də işləyən proqrama gedir.

### Köçürməyin digər yolları

- **Kalkulyator**: *Kopyala* düyməsi (Classic) və *Kalkulyator > Kopyala* (bütün üzlər) nəticəni mübadilə buferinə
  qoyur.
- **Ekran tutucu** (Alt+Shift+Ins): sahəni oxlar və Shift+oxlarla yerdəyişdirin və ölçüsünü dəyişin, sonra ekranın
  həmin hissəsini mətn kimi köçürmək üçün Enter basın -- yaxud sahəni siçanla çəkin, buraxanda köçürülür. Esc və ya
  sağ klik köçürmədən çıxır.
- **Sütun cəmi** (redaktorda Alt+Ins, şaquli bloklar açıq olanda): işarələnmiş sütundakı ədədləri toplayır və cəmi
  mübadilə buferinə qoyur.

## Siçan və əsas seçmə

Linux-da əslində iki mübadilə buferi var:

- **mübadilə buferi**, Köçürmə ilə doldurulur və Yapışdırma ilə oxunur;
- **əsas seçmə**, sadəcə mətni seçməklə doldurulur və orta siçan düyməsi ilə yapışdırılır.

Navigator eyni qaydaya əməl edir. Redaktorda, konsolda və ya daxiletmə sətrində mətn üzərindən sürüşdürəndə o
əsas seçməyə çevrilir, **orta klik** isə əsas seçməni yapışdırır. **Cüt klik** sözü seçir.

Navigator siçanı özü işlətdiyi üçün terminalınızın öz siçan seçməsi Navigator işləyərkən əlçatmazdır. Ondan
yenə də istifadə etmək üçün (mətni terminalın qaydası ilə seçmək və ya onun sağ klik menyusuna çatmaq üçün)
sürüşdürərkən və ya klik edərkən **Shift basılı saxlayın**. Bu, əksər terminallarda işləyir.

## Terminalınızın öz yapışdırması

Terminalınızın öz yapışdırma düyməsi, adətən **Ctrl+Shift+V**, və menyusunda Yapışdır bəndi var. Bu yapışdırmanı
terminal edir: masaüstünün mübadilə buferini Navigator-ə sanki özünüz yazmısınız kimi daxil edir. Navigator-in
parametrlərindən və mübadilə buferi alətinin quraşdırılıb-quraşdırılmamasından asılı olmayaraq işləyir.

Buna görə başqa proqramdan köçürülmüş mətni yapışdırmaq yaxşı işləyə bilər, Navigator-dən *kənara* köçürmək isə
işləməyə bilər: birinci istiqamət terminalın işidir, ikincisi Navigator-in.

## "Sistem mübadilə buferini işlət" parametri

**Seçimlər > Konfiqurasiya > Sistemi qur > Sistem mübadilə buferini işlət**

- **Açıq** (defolt): Köçürmə mətni masaüstünüzün mübadilə buferinə qoyur ki, digər proqramlar onu yapışdıra bilsin,
  Yapışdırma isə masaüstünün mübadilə buferini oxuyur.
- **Bağlı**: Navigator DOS Navigator-də olduğu kimi öz şəxsi mübadilə buferini saxlayır. Köçürdüyünüz heç nə
  Navigator-dən çıxmır. Terminalınızın öz yapışdırması (Ctrl+Shift+V) yenə də masaüstünün mübadilə buferindəkini
  gətirir.

Bu parametr necə olursa olsun, Navigator sonuncu köçürdüyünüzün öz nüsxəsini həmişə saxlayır.

## Terminal qeydləri

Bəzi terminallar Navigator düymələri görməzdən əvvəl onları özləri üçün saxlayır və proqramın mübadilə buferindən
istifadə etməsinə icazə verib-verməmələri ilə fərqlənirlər.

| Terminal                                  | Özü üçün tutur                                | Navigator-ə mübadilə buferini işlətməyə icazə verir | Nə etməli                                |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Köçürmə: bəli. Yapışdırma: əvvəlcə sizdən soruşur | Düymələri sərbəst buraxın (aşağıda)   |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (dəyişmək olmur)          | Xeyr                             | Mübadilə buferi aləti quraşdırın; Ctrl+C/X/V işlədin |
| **PyCharm və digər JetBrains terminalları** | –                                           | Xeyr                             | Mübadilə buferi aləti quraşdırın         |

### Ghostty

Defolt olaraq Ghostty öz seçməsini köçürmək üçün **Ctrl+Ins**, əsas seçməni yapışdırmaq üçün **Shift+Ins**
işlədir, ona görə bu düymələr Navigator-ə heç çatmır. O, həmçinin sürüşdürmək üçün Shift+PgUp, Shift+PgDn,
Shift+Home və Shift+End işlədir, redaktor isə mətni işarələmək üçün onlara ehtiyac duyur. Bunu Ghostty-nin
konfiqurasiya faylına əlavə edin və Ghostty-ni yenidən başladın (bütün pəncərələri bağlayın; yeni sekma kifayət
etmir):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Ghostty-nin özündə yenə də Ctrl+Shift+C və Ctrl+Shift+V ilə köçürüb yapışdıra bilərsiniz.

Ghostty proqramın mübadilə buferini *oxumasından* əvvəl icazə istəyir. Mübadilə buferi aləti quraşdırılmayıbsa,
Navigator cavabınızı gözləmir və öz sonuncu köçürməsini yapışdırır. Navigator-in soruşmadan mübadilə buferini
oxumasına icazə vermək üçün əlavə edin:

```
clipboard-read = allow
```

Ghostty-nin hansı düymələri təyin etdiyini görmək üçün `ghostty +list-keybinds --default` işlədin.

### xfce4-terminal, GNOME Terminal, Tilix

Bu terminalların hamısı eyni kitabxana (VTE) üzərində qurulub və **Ctrl+Ins** (köçürmə) ilə **Shift+Ins** (əsas
seçməni yapışdırma) düymələrini özü emal edir. Bu düymələri geri qaytaran parametr yoxdur, ona görə əvəzinə
**Ctrl+C / Ctrl+X / Ctrl+V** (və ya Ctrl+Alt+C / X / V) işlədin.

Onlar həmçinin proqramın mübadilə buferindən istifadə xahişlərini yox sayır, ona görə Navigator-dən kənara
köçürmək üçün **mübadilə buferi aləti tələb olunur**.

**xfce4-terminal**-da, üstəlik *Edit > Preferences > Advanced* açın və **Disable all menu access keys** ilə
**Disable menu shortcut key** seçimlərini yandırın. Əks halda terminal Navigator-in işlətdiyi Alt+E, Alt+F, Alt+V,
Alt+T, Alt+B, Alt+H və F10 düymələrində öz menyularını açır. Bunun mübadilə buferi ilə əlaqəsi yoxdur, amma
qarşılaşacağınız növbəti şey budur.

### PyCharm və digər JetBrains IDE-ləri

Daxili terminal proqramın mübadilə buferindən istifadə xahişlərini yox sayır, ona görə mübadilə buferi aləti
quraşdırın. *Sistem mübadilə buferini işlət* bağlı olanda Navigator daxilində köçürmə və yapışdırma onsuz da işləyir.

## Mübadilə buferi aləti olmadan

Navigator mübadilə buferi aləti quraşdırılmadan da işləyir:

- **Navigator daxilində** köçürmə və yapışdırma işləyir. Masaüstünün mübadilə buferini oxumaq mümkün olmayanda
  Navigator öz sonuncu köçürməsini yapışdırır. Bu ilk dəfə baş verəndə mesaj mübadilə buferi aləti
  quraşdırmağı təklif edir.
- **Navigator-dən** digər proqramlara köçürmək yalnız terminalınız xahişi qəbul edirsə işləyir (Ghostty edir;
  xfce4-terminal, GNOME Terminal və PyCharm etmir).
- Digər proqramlardan **Navigator-ə** yapışdırmaq terminalınızın öz yapışdırma düyməsi (Ctrl+Shift+V) ilə həmişə
  işləyir.

Problem ondadır ki, Navigator-in Yapışdırması onda başqa proqramda sonra köçürdüyünüzü deyil, *Navigator-də
sonuncu köçürdüyünüzü* yapışdıra bilər.

## Uzaq serverdə ssh ilə

Navigator-i başqa maşında ssh ilə işlədəndə Navigator *orada* işləyir, amma istədiyiniz mübadilə buferi *sizin*
kompüterinizdədir. Serverdəki mübadilə buferi aləti təkbaşına kömək edə bilməz: serverdə masaüstü yoxdur, ona görə
orada `xclip`-in mətni qoyacağı yer yoxdur. Boşluğu aşmağın üç yolu var və birdən çoxunu işlədə bilərsiniz.

**Navigator daxilində köçürmək və yapışdırmaq nə qurmağınızdan asılı olmayaraq həmişə işləyir.** Kompüterinizdəki
mübadilə buferinə çatmaq mümkün olmayanda Navigator öz sonuncu köçürməsini yapışdırır.

### Daxil etmək: terminalınızın yapışdırma düyməsi

Terminalınızın öz yapışdırması (adətən **Ctrl+Shift+V** və ya menyusu) yerli mübadilə buferinizi ssh sessiyasına
yazır. Heç bir quraşdırma tələb etmir və kompüterinizdən mətn gətirməyin ən sürətli yoludur, çünki onu götürmək
üçün heç nə geri getmir. Navigator-in öz Yapışdırma düymələri yalnız Navigator-də köçürdüyünüz mətn üçün lazımdır.

### Çıxarmaq: terminalınız (OSC 52)

Navigator yerli terminalınızdan OSC 52 adlı terminal imkanı ilə köçürülmüş mətni mübadilə buferinizə qoymağı
xahiş edir. Xahiş ssh bağlantısı ilə hər digər çıxış kimi gedir, ona görə serverdə heç nə tələb etmir. İşləməsi
**yerli** terminalınızdan asılıdır:

| Terminal                                  | Çıxarmaq                                         |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | İşləyir                                          |
| kitty                                     | İşləyir (`clipboard_control` `write-clipboard`-a icazə verməlidir, defolt olaraq verir) |
| Alacritty                                 | İşləyir (`[terminal]`-dakı `osc52` `Disabled` olmamalıdır) |
| xfce4-terminal, GNOME Terminal, Tilix     | Dəstəklənmir; X11 yönləndirməsini işlədin (aşağıda) |
| PyCharm və digər JetBrains terminalları   | Dəstəklənmir                                     |

Terminalınızı Navigator olmadan sınamaq üçün bunu serverdə işlədin, sonra kompüterinizdə yapışdırın:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

`hello` gəlib çatırsa, Navigator-dən kənara köçürmək də işləyir. Çatmırsa, terminalınız OSC 52-ni yox sayır.

OSC 52 mübadilə buferini *oxuya* da bilər, amma əksər terminallar bunu rədd edir və ya əvvəlcə sizdən soruşur,
ona görə daxil etmək üçün terminalın yapışdırma düyməsini işlədin.

### Hər iki istiqamət: X11 yönləndirməsi

ssh X11 bağlantılarını serverdən kompüterinizə geri daşıya bilər. Onda serverdə masaüstünüzə aparan `DISPLAY`
olur və serverdəki Navigator-in mübadilə buferi aləti terminalınızın nəyi dəstəkləməsindən asılı olmayaraq
köçürmək və yapışdırmaq üçün **sizin** mübadilə buferinizə çatır.

Sizə lazımdır:

- **Kompüterinizdə**: X serveri. Hər X11 masaüstündə var; Wayland-də XWayland işi görür və mübadilə buferini
  Wayland proqramları ilə bölüşür.
- **Serverdə**: `xclip` (və ya `xsel`) və `xauth` (`sudo apt install xclip xauth` və ya `sudo dnf install xclip
  xorg-x11-xauth`) və `/etc/ssh/sshd_config`-də `X11Forwarding yes`; əksər distributivlər bunu onsuz da
  təyin edir. `sudo sshd -T | grep -i x11forwarding` ilə yoxlayın.

Sonra **`-Y`** ilə qoşulun:

```sh
ssh -Y user@server
```

İlk dəfə `/usr/bin/xauth: file /home/user/.Xauthority does not exist` görə bilərsiniz. Bu zərərsizdir: `xauth`
faylı yaradır və mesaj bir daha gəlmir. İşlədiyini yoxlamaq üçün:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Navigator-i həmin sessiyadan, *Sistem mübadilə buferini işlət* açıq olmaqla başladın. Həmin serverə hər qoşulanda
X11-i yönləndirmək üçün bunu kompüterinizdəki `~/.ssh/config` faylına əlavə edin:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Bilməli olduqlarınız:

- **Təhlükəsizlik.** `-Y` serverə X sessiyanıza etibar edir: onun üzərindəki proqram və ya orada root olan hər kəs
  qoşulu olduğunuz müddətdə düymə basışlarınızı, ekranınızı və mübadilə buferinizi oxuya bilər. Yalnız
  etibar etdiyiniz serverlərlə işlədin. Adi `-X` serveri məhdudlaşdırır, amma məhdudiyyət `xclip`-in mübadilə
  buferinizi oxumasına da mane ola bilər, ona görə yapışdırma işləməyə bilər.
- **Yapışdırma qısa gecikmə ilə olur.** Navigator-in hər yapışdırması serverdə `xclip` başladır, o da mübadilə
  buferinizi şəbəkə ilə gətirir. İnternet üzərindən bir neçə yüz millisaniyə normaldır. Terminalınızın yapışdırma
  düyməsi bu gediş-gəlişdən qaçır. Gətirmə 2 saniyədən çox çəkərsə, Navigator əlindən əl çəkir və öz sonuncu
  köçürməsini yapışdırır.
- **Köçürmə qoşulmanı kəsəndə yox ola bilər.** `xclip` köçürülmüş mətni serverdən verməyə davam edir, ona görə
  sonradan lazım olacaqsa, çıxmazdan əvvəl onu kompüterinizdə bir yerə yapışdırın.

### tmux və ya screen daxilində

**tmux** daxilində tmux-un OSC 52 köçürmə xahişlərini terminalınıza ötürməsi üçün `~/.tmux.conf` faylına əlavə
edin:

```
set -g set-clipboard on
```

X11 yönləndirməsi tmux-da, tmux sessiyası yönləndirmə ilə ssh sessiyasından başladılıbsa, işləyir. Daha əvvəl
yaradılmış və ya yeni bağlantıdan yenidən qoşulmuş sessiya köhnə `DISPLAY`-i saxlayır. Orada `export DISPLAY=...`
ilə yeni dəyəri verin və ya Navigator-i yeni tmux pəncərəsində başladın.

Köçürəndə terminal cəfəng simvollar çap edirsə, Navigator-i `NAVKIT_CLIPBOARD=off nav` ilə başladaraq terminal
yolunu söndürə bilərsiniz.

## Çətinliklərin aradan qaldırılması

**Köçürmə heç nə etmir və ya mətn digər proqramlara çatmır.**
Mübadilə buferi aləti quraşdırılmayıb və terminalınız Navigator-in xahişini yox sayır. `xclip` və ya
`wl-clipboard` quraşdırın (bax: [Tez başlanğıc](#tez-başlanğıc)).

**Yapışdırma indicə başqa proqramda köçürdüyümü deyil, köhnə mətni yapışdırır.**
Navigator masaüstünün mübadilə buferini oxuya bilmədi və öz sonuncu köçürməsini işlətdi. Mübadilə buferi aləti
quraşdırın. Ghostty-də `clipboard-read = allow` da təyin edə bilərsiniz. O vaxta qədər terminalınızın yapışdırma
düyməsini (Ctrl+Shift+V) işlədin.

**Shift+Ins Ctrl+V-dən fərqli bir şey yapışdırır.**
Terminalınız Shift+Ins-i tutdu və mübadilə buferi əvəzinə *əsas seçməni* (hər yerdə sonuncu seçdiyiniz mətni)
yapışdırdı. Ghostty-də yuxarıda göstərildiyi kimi onu sərbəst buraxın. xfce4-terminal və GNOME Terminal-da
Ctrl+V işlədin.

**Düymə heç nə etmir.**
Yəqin ki, terminalınız və ya masaüstünüz o düyməni özü üçün saxlayır. Navigator-in mənbə qaydasından işlədəndə
əslində nəyin gəldiyini görə bilərsiniz:

```sh
./venv/bin/python tools/keyprobe.py
```

Düyməni basın. Heç nə çap olunmursa, terminal onu saxladı. Çıxmaq üçün `q` düyməsini iki dəfə basın. Yuxarıda
sadalanan düymələrdən birini işlədin və ya özünüzünkünü təyin edin (növbəti bölmə).

**ssh ilə kopyalanmış mətn kompüterimə heç çatmır.**
Serverdə masaüstü yoxdur və yerli terminalınız OSC 52-ni yox sayır. X11 yönləndirməsini (`ssh -Y`) və ya OSC 52
dəstəkləyən terminal işlədin; bax: [Uzaq serverdə ssh ilə](#uzaq-serverdə-ssh-ilə).

**ssh ilə yapışdırma bir az çəkir.**
X11 yönləndirməsi ilə hər yapışdırma mübadilə buferinizi şəbəkə ilə gətirir. Kompüterinizdən gələn mətn üçün
terminalın yapışdırma düyməsini (Ctrl+Shift+V) işlədin; gediş-gəliş tələb etmir.

**Bir terminalda işləyir, digərində işləmir.**
Bu gözləniləndir. Həmin terminala [Terminal qeydləri](#terminal-qeydləri) bölməsində baxın.

## Düymələri dəyişmək

Hər düyməni **Seçimlər > Konfiqurasiya > Düymə təyinatları** ilə və ya `~/.config/navigator/keybindings.ini`
faylında dəyişmək sizin ixtiyarınızdadır. Əmrin bir neçə düyməsi ola bilər, vergüllə ayrılır:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Düymə eyni yerdə yalnız bir əmrə məxsus ola bilər. Redaktorda Ctrl+C-ni başqa şeyə vermək üçün əvvəlcə onu
`clipboard_copy`-dən götürün.

Navigator faylı ilk başladıqda bütün defoltları ilə yazır və orada yazılanı saxlayır. Faylınız defoltlardakı
dəyişiklikdən köhnədirsə, köhnə düymələrinizi saxlayır. Düymə təyinatları dialoqunda əmri seçin və yenilərini
almaq üçün **Defolt** düyməsini basın.
