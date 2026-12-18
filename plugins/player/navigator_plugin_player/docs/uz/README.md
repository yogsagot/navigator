# Pleyer

Pleyer plagini siz ishlayotganingizda fonda musiqa chaladi: paneldagi qoʻshiqlarni yoki butun jildlarni tanlang va
ularni ijro eting, kichik oyna esa navbatni koʻrsatadi. U [mpv](https://mpv.io) dan foydalanadi, u oʻrnatilgan
boʻlishi kerak (`mpv` paketi); usiz buyruqlar xira boʻladi va buni aytadi.

## Ijro etish

`Yordamchi dasturlar > Plaginlar > Pleyer navbati` yoki ovoz faylining yoxud jildning oʻng tugma menyusi
(*Plaginlar* ostida):

| Buyruq | Nima qiladi |
|---|---|
| *Tanlanganni ijro etish* | Tanlangan fayllarni (yoki kursor ostidagisini) navbatdagining oʻrniga hozir ijro etadi |
| *Navbatga qoʻshish* | Ularni navbatdagidan keyin qoʻshadi; hech narsa chalinmayotgan boʻlsa, ularni ijro etadi |
| *Pleyerni koʻrsatish* | Navbat oynasini ochadi |
| *Toʻxtatish* | Ijroni toʻxtatadi va navbatni boʻshatadi |

Jild ichidagi hamma narsa bilan butunligicha ijro etiladi. Pleylistlar (`.m3u`, `.pls`, `.cue`) oʻzlaridagi roʻyxat
boʻyicha ijro etiladi.

## Pleyer oynasi

Oyna nima chalinayotganini, u qanchalik oldinga borganini, ovoz balandligini va navbatni koʻrsatadi (`▶` chalinayotgan
trekni belgilaydi). Uni yopish musiqani toʻxtatmaydi; *Pleyerni koʻrsatish* uni yana ochadi. Uning tugmalari:

| Tugma | Nima qiladi |
|---|---|
| `Space` | Pauza yoki yana ijro etish |
| `Enter` | Kursor ostidagi trekni ijro etish |
| `Ctrl+Right` / `Ctrl+Left` | Keyingi / oldingi trek |
| `Right` / `Left` | Oldinga / orqaga oʻtkazish (5 soniya) |
| `Gray +` / `Gray -` | Ovozni balandlatish / pasaytirish |
| `Ins` | Paneldagi tanlanganni navbatga qoʻshish |
| `Del` | Kursor ostidagi trekni navbatdan olib tashlash |

Xuddi shular oynaning *Pleyer* menyusida ham bor va ularni `Parametrlar > Konfiguratsiya > Tugma biriktirishlari`
da boshqa tugmalarga biriktirish mumkin.

## Navigator yopilganda

Musiqa toʻxtaydi. `stop_on_exit` oʻchiq boʻlsa, u chalishda davom etadi va keyingi Navigator oʻsha navbatni oladi.

## Sozlamalar

`navigator.ini` ichida, `[plugin_player]` ostida:

| Sozlama | Nima qiladi |
|---|---|
| `enter_plays` | Ovoz faylida `Enter` uni `extensions.ini` aytganining oʻrniga ijro etadi (boshida oʻchiq) |
| `stop_on_exit` | Navigator yopilganda musiqa toʻxtaydi (boshida yoqiq) |
| `mpv_options` | mpv nima bilan ishga tushiriladi (boshida `--no-video`: faqat ovoz) |
| `seek_seconds` | `Left` va `Right` qanchaga oʻtkazadi (5) |
