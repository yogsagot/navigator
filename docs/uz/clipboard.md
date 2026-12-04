# Navigator'da nusxa olish va qoʻyish

Terminal dasturi ichida nusxa olish va qoʻyish koʻrinadiganidan murakkabroq. Navigator oʻz oynasiga ega emas, shuning uchun grafik muharrir kabi ish stolingizning almashinuv buferi bilan bevosita gaplasha olmaydi. Unga yetishning ikki yoʻli bor:

- **Kichik almashinuv buferi vositasi**, kompyuteringizga oʻrnatilgan (X11 da `xclip` yoki `xsel`, Wayland da `wl-clipboard`). Navigator matnni vositaga beradi, vosita uni almashinuv buferiga qoʻyadi. Bu ishonchli yoʻl.
- **Terminalingiz.** Navigator terminaldan matnni almashinuv buferiga qoʻyishni yoki uni qaytarib oʻqishni soʻrashi mumkin. Baʼzi terminallar buni qiladi, baʼzilari avval sizdan soʻraydi, baʼzilari soʻrovni butunlay eʼtiborsiz qoldiradi.

Bundan tashqari, terminallar baʼzi tugmalarni oʻzlari uchun saqlab qoladi, shuning uchun bir terminalda nusxa oladigan tugma boshqasida Navigator'ga umuman yetib kelmasligi mumkin. Bu qoʻllanma qayerda nima ishlashini va hammasi oʻzi ishlashi uchun nimani sozlashni tushuntiradi.

## Tez boshlash

1. **Almashinuv buferi vositasini oʻrnating.** Qanday ish stoli seansi ishlatayotganingizni bilib oling:

   ```sh
   echo $XDG_SESSION_TYPE
   ```

   Keyin u uchun vositani oʻrnating:

   | Seans     | Debian, Ubuntu, Mint          | Fedora                         |
   |-----------|-------------------------------|--------------------------------|
   | `x11`     | `sudo apt install xclip`      | `sudo dnf install xclip`       |
   | `wayland` | `sudo apt install wl-clipboard` | `sudo dnf install wl-clipboard` |

   `xsel` ham `xclip` kabi ishlaydi; ulardan bittasi yetarli.

2. **Muharrirda Ctrl+C, Ctrl+X va Ctrl+V dan foydalaning.** Ular hozirgacha sinalgan har bir terminalda ishlaydi.

3. **Ghostty ishlatsangiz**, `~/.config/ghostty/config` ga (yoki `config.ghostty` ga) quyidagi satrlarni qoʻshing va Ghostty'ni qayta ishga tushiring:

   ```
   keybind = ctrl+insert=unbind
   keybind = shift+insert=unbind
   ```

Koʻpchilikka shuning oʻzi yetadi. Qoʻllanmaning qolgan qismi uning tafsilotlari. Navigator'ni serverda ssh orqali ishlatyapsizmi? [Masofaviy serverda ssh orqali](#masofaviy-serverda-ssh-orqali) boʻlimiga qarang.

## Tugmalar

Tugmalar Navigator'ning qayerida ekaningizga bogʻliq.

### Muharrirda (F4)

| Nima uchun                                 | Bosing                              |
|--------------------------------------------|-------------------------------------|
| Nusxa olish                                | **Ctrl+C**, Ctrl+Ins yoki Ctrl+Alt+C |
| Qirqib olish                               | **Ctrl+X**, Shift+Del yoki Ctrl+Alt+X |
| Qoʻyish                                    | **Ctrl+V**, Shift+Ins yoki Ctrl+Alt+V |
| Belgilangan blokni nusxalamay oʻchirish    | Ctrl+Del                            |

Toʻrttasi ham **Muharrir** menyusining yuqorisida bor (muharrir faol boʻlganda menyu satrida turadi).

Nusxa olish va qirqish belgilangan blokda ishlaydi. Blokni belgilash uchun kursorni siljitayotganda Shift ni bosib turing yoki sichqoncha bilan torting.

Tugmalarning uchta toʻplami bor, chunki hech bir toʻplam hamma joyda ishlamaydi:

- **Ctrl+Ins / Shift+Del / Shift+Ins** — asl DOS Navigator tugmalari. Baʼzi terminallar Ctrl+Ins va Shift+Ins ni oʻzlari uchun saqlaydi ([Terminal eslatmalari](#terminal-eslatmalari) boʻlimiga qarang).
- **Ctrl+C / Ctrl+X / Ctrl+V** — har bir boshqa dastur ishlatadigan tugmalar.
- **Ctrl+Alt+C / Ctrl+Alt+X / Ctrl+Alt+V** — zaxira toʻplam, terminalingiz yoki ish stolingiz boshqa ikkitasini olib qoʻysa.

> **DOS Navigator'dan kelyapsizmi?** Uning muharriri Ctrl+C, Ctrl+X va Ctrl+V ni Page Down, kursorni pastga va qoʻyish/ustiga yozish almashtirgichi uchun ishlatgan (WordStar tugmalari). Navigator ularni oʻrniga almashinuv buferi uchun ishlatadi. PgDn, Down va Ins bu ishlarni hamon bajaradi. Boshqa WordStar tugmalari (Ctrl+K…, Ctrl+Q…, Ctrl+E, Ctrl+S va hokazo) ham standart boʻyicha biriktirilmagan; ularni qaytarish uchun Parametrlar > Konfiguratsiya > Tugma biriktirishlari > Yuklash orqali `keybindings_wordstar.ini` ni yoki DN ning Ctrl+C/X/V ni ham olish uchun `keybindings_dn151.ini` ni yuklang.

### Muloqot oynalarining kiritish satrlarida va buyruq satrida

| Nima uchun | Bosing                                                                                               |
|------------|------------------------------------------------------------------------------------------------------|
| Nusxa olish | Ctrl+Ins: tanlangan qismdan, hech narsa tanlanmagan boʻlsa, butun satrdan nusxa oladi. Ctrl+C tanlangan qismdan nusxa oladi. |
| Qirqish    | Shift+Del                                                                                            |
| Qoʻyish    | Shift+Ins yoki Ctrl+V                                                                                |

Satrdagi matnni tanlash uchun Shift ni bosib turib kursorni siljiting yoki sichqoncha bilan torting.

Panellar ostidagi buyruq satrida **Ctrl+E va Ctrl+X buyruqlar tarixi boʻylab orqaga va oldinga oʻtadi**, shuning uchun u yerda Ctrl+X qirqmaydi.

### Konsolda (Ctrl+O)

Matnni sichqoncha bilan tortib tanlang yoki soʻzni ikki marta bosing. Keyin:

| Nima uchun | Bosing                                                                  |
|------------|-------------------------------------------------------------------------|
| Nusxa olish | Ctrl+Ins yoki hech qanday dastur ishlamayotganda Ctrl+C                |
| Qoʻyish    | Terminalingizning oʻz qoʻyish tugmasi (odatda Ctrl+Shift+V) yoki oʻrta tugmani bosish |

Konsolda dastur ishlayotganda Ctrl+C shu dasturga boradi (odatda uni toʻxtatish uchun), kutganingizdek. Siz qoʻygan matn ham ishlayotgan dasturga boradi.

### Nusxa olishning boshqa yoʻllari

- **Kalkulyator**: *Nusxa* tugmasi (Classic) va *Kalkulyator > Nusxa* (har bir koʻrinish) natijani almashinuv buferiga qoʻyadi.
- **Ekranni olish** (Alt+Shift+Ins): sohani strelkalar va Shift+strelkalar bilan siljiting va kattalashtiring, keyin ekranning shu qismini matn sifatida nusxalash uchun Enter ni bosing — yoki sohani sichqoncha bilan torting, qoʻyib yuborganingizda nusxalanadi. Esc yoki oʻng tugma nusxalamasdan chiqadi.
- **Ustun yigʻindisi** (muharrirda Alt+Ins, vertikal bloklar yoqilgan): belgilangan ustundagi raqamlarni qoʻshadi va yigʻindini almashinuv buferiga qoʻyadi.

## Sichqoncha va birlamchi tanlash

Linux'da aslida ikkita almashinuv buferi bor:

- **almashinuv buferi**, Nusxa bilan toʻldiriladi va Qoʻyish bilan oʻqiladi;
- **birlamchi tanlash**, shunchaki matnni tanlash bilan toʻldiriladi va sichqonchaning oʻrta tugmasi bilan qoʻyiladi.

Navigator ham shu odatga amal qiladi. Muharrirda, konsolda yoki kiritish satrida matn ustida tortsangiz, u birlamchi tanlashga aylanadi, **oʻrta tugmani bosish** esa birlamchi tanlashni qoʻyadi. **Ikki marta bosish** soʻzni tanlaydi.

Navigator sichqonchani oʻzi ishlatgani uchun, u ishlayotganda terminalingizning oʻz sichqoncha tanlashiga yetib boʻlmaydi. Baribir undan foydalanish uchun (matnni terminal usulida tanlash yoki uning oʻng tugma menyusiga yetish uchun) tortayotganda yoki bosayotganda **Shift ni bosib turing**. Bu koʻp terminallarda ishlaydi.

## Terminalingizning oʻz qoʻyishi

Terminalingizning oʻz qoʻyish tugmasi bor, odatda **Ctrl+Shift+V**, va menyusida Qoʻyish bandi. Bu qoʻyishni terminalning oʻzi bajaradi: u ish stolining almashinuv buferini Navigator'ga siz terganingizdek tering. U Navigator'ning sozlamalaridan va almashinuv buferi vositasi oʻrnatilgan-oʻrnatilmaganidan qatʼi nazar ishlaydi.

Shuning uchun boshqa dasturda nusxalangan matnni qoʻyish yaxshi ishlashi, Navigator'*dan* nusxa olish esa ishlamasligi mumkin: birinchi yoʻnalish terminalning ishi, ikkinchisi Navigator'ning.

## «Tizim almashinuv buferini ishlatish» sozlamasi

**Parametrlar > Konfiguratsiya > Tizimni sozlash > Tizim almashinuv buferini ishlatish**

- **Yoqilgan** (standart): Nusxa matnni ish stolingizning almashinuv buferiga qoʻyadi, shunda boshqa dasturlar uni qoʻya oladi, Qoʻyish esa ish stolining almashinuv buferini oʻqiydi.
- **Oʻchirilgan**: Navigator DOS Navigator kabi oʻzining shaxsiy almashinuv buferini saqlaydi. Nusxalagan hech narsangiz Navigator'dan tashqariga chiqmaydi. Terminalingizning oʻz qoʻyishi (Ctrl+Shift+V) ish stoli almashinuv buferida nima boʻlsa, uni baribir olib keladi.

Bu qanday sozlanganidan qatʼi nazar, Navigator oxirgi nusxalaganingizning oʻz nusxasini doim saqlaydi.

## Terminal eslatmalari

Baʼzi terminallar tugmalarni Navigator ularni koʻrmasdan oldin oʻzlari uchun saqlab qoladi va dasturga almashinuv buferidan foydalanishga ruxsat berish-bermasligi bilan farq qiladi.

| Terminal                                  | Oʻzi uchun oladi                              | Navigator almashinuv buferidan foydalana oladimi | Nima qilish kerak                        |
|-------------------------------------------|-----------------------------------------------|----------------------------------|------------------------------------------|
| **Ghostty**                               | Ctrl+Ins, Shift+Ins, Shift+PgUp/PgDn/Home/End | Nusxa: ha. Qoʻyish: avval sizdan soʻraydi | Tugmalarni ajratish (pastda)             |
| **xfce4-terminal, GNOME Terminal, Tilix** | Ctrl+Ins, Shift+Ins (oʻzgartirib boʻlmaydi)   | Yoʻq                             | Almashinuv buferi vositasini oʻrnating; Ctrl+C/X/V dan foydalaning |
| **PyCharm va boshqa JetBrains terminallari** | –                                          | Yoʻq                             | Almashinuv buferi vositasini oʻrnating   |

### Ghostty

Standart boʻyicha Ghostty **Ctrl+Ins** ni oʻzining tanlovidan nusxa olish uchun va **Shift+Ins** ni birlamchi tanlashni qoʻyish uchun ishlatadi, shuning uchun bu tugmalar Navigator'ga hech qachon yetib bormaydi. U yana Shift+PgUp, Shift+PgDn, Shift+Home va Shift+End ni aylantirish uchun ishlatadi, muharrir esa ularni matnni belgilash uchun kerak qiladi. Buni Ghostty'ning konfiguratsiya fayliga qoʻshing va Ghostty'ni qayta ishga tushiring (hamma oynalarni yoping; yangi varaq yetarli emas):

```
keybind = ctrl+insert=unbind
keybind = shift+insert=unbind
keybind = shift+page_up=unbind
keybind = shift+page_down=unbind
keybind = shift+home=unbind
keybind = shift+end=unbind
```

Ghostty'ning oʻzida nusxa olish va qoʻyishni Ctrl+Shift+C va Ctrl+Shift+V bilan hamon bajarish mumkin.

Ghostty dasturga almashinuv buferini *oʻqishga* ruxsat berishdan oldin soʻraydi. Almashinuv buferi vositasi oʻrnatilmagan boʻlsa, Navigator javobingizni kutmaydi va oʻrniga oʻzining oxirgi nusxasini qoʻyadi. Navigator almashinuv buferini soʻramasdan oʻqishi uchun quyidagini qoʻshing:

```
clipboard-read = allow
```

Ghostty qaysi tugmalarni biriktirganini koʻrish uchun `ghostty +list-keybinds --default` ni ishga tushiring.

### xfce4-terminal, GNOME Terminal, Tilix

Bu terminallarning hammasi bir xil kutubxonada (VTE) qurilgan, u **Ctrl+Ins** (nusxa olish) va **Shift+Ins** (birlamchi tanlashni qoʻyish) ni oʻzi boshqaradi. Bu tugmalarni qaytarib beradigan sozlama yoʻq, shuning uchun oʻrniga **Ctrl+C / Ctrl+X / Ctrl+V** (yoki Ctrl+Alt+C / X / V) dan foydalaning.

Ular dasturning almashinuv buferidan foydalanish soʻrovlarini ham eʼtiborsiz qoldiradi, shuning uchun Navigator'dan nusxa olish uchun **almashinuv buferi vositasi shart**.

**xfce4-terminal** da yana *Edit > Preferences > Advanced* ni oching va **Disable all menu access keys** hamda **Disable menu shortcut key** ni yoqing. Aks holda terminal Navigator ishlatadigan Alt+E, Alt+F, Alt+V, Alt+T, Alt+B, Alt+H va F10 da oʻzining menyularini ochadi. Bunun almashinuv buferiga aloqasi yoʻq, lekin bu siz duch keladigan keyingi narsa.

### PyCharm va boshqa JetBrains IDE lari

Ichki terminal dasturning almashinuv buferidan foydalanish soʻrovlarini eʼtiborsiz qoldiradi, shuning uchun almashinuv buferi vositasini oʻrnating. *Tizim almashinuv buferini ishlatish* oʻchirilgan boʻlsa, Navigator ichida nusxa olish va qoʻyish vositasiz ishlaydi.

## Almashinuv buferi vositasisiz

Navigator almashinuv buferi vositasi oʻrnatilmagan boʻlsa ham ishlaydi:

- **Navigator ichida** nusxa olish va qoʻyish ishlaydi. Ish stolining almashinuv buferini oʻqib boʻlmasa, Navigator oʻzining oxirgi nusxasini qoʻyadi. Bu birinchi marta sodir boʻlganda, xabar almashinuv buferi vositasini oʻrnatishni taklif qiladi.
- **Navigator'dan** boshqa dasturlarga nusxa olish faqat terminalingiz soʻrovni qabul qilsagina ishlaydi (Ghostty qabul qiladi; xfce4-terminal, GNOME Terminal va PyCharm qabul qilmaydi).
- Boshqa dasturlardan **Navigator'ga** qoʻyish terminalingizning oʻz qoʻyish tugmasi (Ctrl+Shift+V) bilan har doim ishlaydi.

Muammo shundaki, Navigator'ning Qoʻyishi shunda boshqa dasturda keyin nusxalaganingizni emas, *Navigator'da oxirgi nusxalaganingizni* qoʻyishi mumkin.

## Masofaviy serverda ssh orqali

Navigator'ni boshqa kompyuterda ssh orqali ishlatsangiz, Navigator *oʻsha yerda* ishlaydi, sizga kerak almashinuv buferi esa *sizning* kompyuteringizda. Serverdagi almashinuv buferi vositasi oʻzicha yordam bera olmaydi: serverda ish stoli yoʻq, shuning uchun u yerdagi `xclip` matnni qoʻyadigan joy topolmaydi. Bu boʻshliqni kesib oʻtishning uch yoʻli bor, ularning bir nechtasini ishlatish mumkin.

**Navigator ichida nusxa olish va qoʻyish nimani sozlasangiz ham har doim ishlaydi.** Kompyuteringizdagi almashinuv buferiga yetib boʻlmasa, Navigator oʻzining oxirgi nusxasini qoʻyadi.

### Qoʻyish: terminalingizning qoʻyish tugmasi

Terminalingizning oʻz qoʻyishi (odatda **Ctrl+Shift+V** yoki menyusi) mahalliy almashinuv buferingizni ssh seansiga tering. U sozlashni talab qilmaydi va kompyuteringizdan matn olib kelishning eng tez yoʻli, chunki uni olish uchun hech narsa qaytib borishi shart emas. Navigator'ning oʻz Qoʻyish tugmalari faqat Navigator'ning ichida nusxalagan matn uchun kerak.

### Nusxa olish: terminalingiz (OSC 52)

Navigator mahalliy terminalingizdan nusxalangan matnni almashinuv buferingizga qoʻyishni OSC 52 deb ataladigan terminal imkoniyati orqali soʻraydi. Soʻrov ssh ulanishi boʻylab har qanday boshqa chiqish kabi boradi, shuning uchun serverda hech narsa kerak emas. U ishlashi-ishlamasligi **mahalliy** terminalingizga bogʻliq:

| Terminal                                  | Nusxa olish                                      |
|-------------------------------------------|--------------------------------------------------|
| Ghostty, WezTerm, foot                    | Ishlaydi                                         |
| kitty                                     | Ishlaydi (`clipboard_control` `write-clipboard` ga ruxsat berishi kerak, standart boʻyicha beradi) |
| Alacritty                                 | Ishlaydi (`[terminal]` dagi `osc52` `Disabled` boʻlmasligi kerak) |
| xfce4-terminal, GNOME Terminal, Tilix     | Qoʻllab-quvvatlanmaydi; X11 uzatishdan foydalaning (pastda) |
| PyCharm va boshqa JetBrains terminallari  | Qoʻllab-quvvatlanmaydi                           |

Terminalingizni Navigator'siz sinash uchun buni serverda ishga tushiring va keyin kompyuteringizda qoʻying:

```sh
printf '\e]52;c;%s\a' "$(printf hello | base64)"
```

`hello` kelsa, Navigator'dan nusxa olish ham ishlaydi. Kelmasa, terminalingiz OSC 52 ni eʼtiborsiz qoldiradi.

OSC 52 almashinuv buferini *oʻqiy* ham oladi, lekin koʻp terminallar rad etadi yoki avval sizdan soʻraydi, shuning uchun qoʻyish uchun terminalning qoʻyish tugmasidan foydalaning.

### Ikkala yoʻnalishda: X11 uzatish

ssh X11 ulanishlarini serverdan kompyuteringizga qaytarib olib yurishi mumkin. Shunda server ish stolingizga olib boradigan `DISPLAY` oladi va serverdagi Navigator'ning almashinuv buferi vositasi terminalingiz nimani qoʻllab-quvvatlashidan qatʼi nazar, nusxa olish va qoʻyish uchun **sizning** almashinuv buferingizga yetadi.

Sizga kerak:

- **Kompyuteringizda**: X serveri. Har qanday X11 ish stolida u bor; Wayland'da XWayland ish beradi va almashinuv buferini Wayland dasturlari bilan baham koʻradi.
- **Serverda**: `xclip` (yoki `xsel`) va `xauth` (`sudo apt install xclip xauth` yoki `sudo dnf install xclip xorg-x11-xauth`), hamda `/etc/ssh/sshd_config` da `X11Forwarding yes`, uni koʻp distributivlar allaqachon oʻrnatgan. `sudo sshd -T | grep -i x11forwarding` bilan tekshiring.

Keyin **`-Y`** bilan ulaning:

```sh
ssh -Y user@server
```

Birinchi marta `/usr/bin/xauth: file /home/user/.Xauthority does not exist` degan xabarni koʻrishingiz mumkin. Bu zararsiz: `xauth` faylni yaratadi va xabar qaytmaydi. Ishlashini tekshirish uchun:

```sh
echo $DISPLAY                            # something like localhost:10.0
echo hello | xclip -selection clipboard  # then paste on your computer
```

Navigator'ni shu seansdan, *Tizim almashinuv buferini ishlatish* yoqilgan holda ishga tushiring. Shu serverga har ulanganingizda X11 ni uzatish uchun kompyuteringizdagi `~/.ssh/config` ga quyidagini qoʻshing:

```
Host server
    ForwardX11 yes
    ForwardX11Trusted yes
```

Bilib qoʻyish kerak:

- **Xavfsizlik.** `-Y` X seansingizni serverga ishonib topshiradi: undagi dastur yoki u yerda root huquqiga ega har kim ulanib turganingizda tugma bosishlaringizni, ekraningizni va almashinuv buferingizni oʻqiy oladi. Undan faqat ishonchli serverlar bilan foydalaning. Oddiy `-X` serverni cheklaydi, lekin cheklov `xclip` ning almashinuv buferingizni oʻqishiga ham toʻsqinlik qilishi mumkin, shuning uchun qoʻyish ishlamasligi mumkin.
- **Qoʻyish biroz kechikadi.** Navigator'ning har bir qoʻyishi serverda `xclip` ni ishga tushiradi, u almashinuv buferingizni tarmoq orqali olib keladi. Internet orqali bir necha yuz millisekund odatiy. Terminalning qoʻyish tugmasi bu aylanma yoʻldan qochadi. Olish 2 soniyadan uzoq davom etsa, Navigator voz kechadi va oʻzining oxirgi nusxasini qoʻyadi.
- **Nusxa uzilganda yoʻqolishi mumkin.** `xclip` nusxalangan matnni serverdan berib turadi, shuning uchun keyin kerak boʻlsa, chiqishdan oldin uni kompyuteringizdagi biror joyga qoʻying.

### tmux yoki screen ichida

**tmux** ichida, tmux OSC 52 nusxa olish soʻrovlarini terminalingizga oʻtkazishi uchun `~/.tmux.conf` ga quyidagini qoʻshing:

```
set -g set-clipboard on
```

X11 uzatish tmux'da tmux seansi uzatish yoqilgan ssh seansidan boshlangan boʻlsagina ishlaydi. Avvalroq yaratilgan yoki yangi ulanishdan qayta ulangan seans eski `DISPLAY` ni saqlaydi. U yerda `export DISPLAY=...` ni yangi qiymat bilan ishga tushiring yoki Navigator'ni yangi tmux oynasida ishga tushiring.

Nusxa olganingizda terminal axlat chiqarsa, Navigator'ni `NAVKIT_CLIPBOARD=off nav` bilan ishga tushirib, terminal yoʻlini oʻchirishingiz mumkin.

## Nosozliklarni bartaraf etish

**Nusxa olish hech narsa qilmaydi yoki matn boshqa dasturlarga yetib bormaydi.**
Almashinuv buferi vositasi oʻrnatilmagan va terminalingiz Navigator'ning soʻrovini eʼtiborsiz qoldiradi. `xclip` yoki `wl-clipboard` ni oʻrnating ([Tez boshlash](#tez-boshlash) boʻlimiga qarang).

**Qoʻyish boshqa dasturda hozirgina nusxalaganimni emas, eski matnni qoʻyadi.**
Navigator ish stolining almashinuv buferini oʻqiy olmadi va oʻzining oxirgi nusxasidan foydalandi. Almashinuv buferi vositasini oʻrnating. Ghostty'da `clipboard-read = allow` ni ham belgilash mumkin. Shungacha terminalingizning qoʻyish tugmasidan (Ctrl+Shift+V) foydalaning.

**Shift+Ins Ctrl+V dan boshqa narsani qoʻyadi.**
Terminalingiz Shift+Ins ni ushlab oldi va almashinuv buferi oʻrniga *birlamchi tanlashni* (istalgan joyda oxirgi ajratgan matningiz) qoʻydi. Ghostty'da uni yuqorida koʻrsatilgandek ajrating. xfce4-terminal va GNOME Terminal'da Ctrl+V dan foydalaning.

**Tugma umuman hech narsa qilmaydi.**
Terminalingiz yoki ish stolingiz, ehtimol, shu tugmani saqlab qoladi. Navigator manba koddan olingan boʻlsa, aslida nima yetib kelayotganini koʻrishingiz mumkin:

```sh
./venv/bin/python tools/keyprobe.py
```

Tugmani bosing. Hech narsa chiqmasa, terminal uni oʻzida saqlagan. Chiqish uchun `q` ni ikki marta bosing. Yuqorida sanalgan boshqa tugmalardan birini ishlating yoki oʻzingiznikini biriktiring (keyingi boʻlim).

**ssh orqali nusxalangan matn kompyuterimga yetib bormaydi.**
Serverda ish stoli yoʻq va mahalliy terminalingiz OSC 52 ni eʼtiborsiz qoldiradi. X11 uzatishdan (`ssh -Y`) yoki OSC 52 ni qoʻllab-quvvatlaydigan terminaldan foydalaning; [Masofaviy serverda ssh orqali](#masofaviy-serverda-ssh-orqali) boʻlimiga qarang.

**ssh orqali qoʻyish biroz vaqt oladi.**
X11 uzatishda har bir qoʻyish almashinuv buferingizni tarmoq orqali olib keladi. Kompyuteringizdan matn uchun terminalingizning qoʻyish tugmasidan (Ctrl+Shift+V) foydalaning; unga aylanma yoʻl kerak emas.

**Bir terminalda ishlaydi, boshqasida ishlamaydi.**
Bu kutilgan hol. Oʻsha terminalni [Terminal eslatmalari](#terminal-eslatmalari) da tekshiring.

## Tugmalarni oʻzgartirish

Har bir tugmani oʻzgartirish sizning ixtiyoringizda: **Parametrlar > Konfiguratsiya > Tugma biriktirishlari** da yoki `~/.config/navigator/keybindings.ini` da. Buyruqda bir nechta tugma boʻlishi mumkin, ular vergul bilan ajratiladi:

```ini
clipboard_cut = shift+delete, ctrl+x, ctrl+alt+x
clipboard_copy = ctrl+insert, ctrl+c, ctrl+alt+c
clipboard_paste = shift+insert, ctrl+v, ctrl+alt+v
```

Tugma bir joyda faqat bitta buyruqqa tegishli boʻlishi mumkin. Muharrirda Ctrl+C ni boshqa narsaga berish uchun avval uni `clipboard_copy` dan olib tashlang.

Navigator birinchi marta ishga tushganda faylni barcha standart qiymatlari bilan yozadi va u yerda yozilganini saqlab qoladi. Faylingiz standartlar oʻzgarishidan eski boʻlsa, u eski tugmalaringizni saqlaydi. Yangilarini olish uchun Tugma biriktirishlari muloqot oynasida buyruqni tanlang va **Standart** ni bosing.
