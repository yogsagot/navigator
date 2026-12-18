# Poçt

mail plagini poçt fayllarını Navigator-un zip açdığı kimi açır: `.eml` (bir məktub) və ya `.mbox` (çoxlu məktubu olan
poçt qutusu) üzərində `Enter` onun içinə keçir. İçindəkilərə `F3` ilə baxın, qoşmaları isə `F5` ilə digər panelə
köçürün. İçəridə heç nə dəyişdirilə bilməz.

## İçində nə var

`.mbox` hər məktub üçün bir qovluq saxlayır; qovluqlar məktubların faylda durduğu ardıcıllıqla nömrələnir, tarix və
mövzu ilə: `12 2026-12-01 Noyabr üçün hesab-faktura`. `.eml` eyni faylları birbaşa saxlayır.

| Fayl | Nədir |
|---|---|
| `message.txt` | Kimdən və kimə olduğu, tarix və mövzu, sonra məktubun mətni |
| `message.html` | Məktubun HTML versiyası, əgər varsa (`F3` onu tərtib olunmuş halda göstərir) |
| `message.eml` | Məktub faylda olduğu kimi, bütün başlıqları ilə |
| Hər qoşma | Öz adı ilə. Eyni adlı iki qoşma nömrələnir (`data (2).csv`); adı olmayan qoşma `attachment-N` adlanır |
| Yönləndirilmiş məktub | `Subject.eml` kimi; `Enter` öz növbəsində onun da içinə keçir |

## Digər poçt faylları

Bu uzantılardan biri olmayan poçt faylı — Thunderbird-in `Inbox` faylı, Maildir-in tək faylı — üzərində `Ctrl+PgDn`
(`Fayl > Arxiv > Arxivi aç`) ilə açılır.

Böyük poçt qutusu açılarkən bir dəfə oxunur; bu zaman görünən pəncərəni `Esc` dayandırır.

## Parametrlər

`navigator.ini`-də `[plugin_mail] enter_opens_mail` (əvvəlcə açıq): söndürüldükdə `.eml` və ya `.mbox` üzərində
`Enter` onu hər hansı digər fayl kimi, poçt proqramınızda açır; `Ctrl+PgDn` yenə də içinə keçir. Dəyişiklik növbəti
başlanğıcda qüvvəyə minir.
