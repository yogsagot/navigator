# Mga utility

## Process list

Ipinapakita ng *Mga utility > Process list* ang mga tumatakbong proseso.

![Ang window ng Process list: walong proseso kasama ang user, estado, bahagi ng CPU, memory at utos nila](shots/process-list.svg)

| Key | Ano ang ginagawa nito |
|---|---|
| Pag-type, `F4` | I-filter ang listahan sa mga prosesong ang utos, pangalan, user o numero ay naglalaman ng teksto; nililinis ito ng `Esc` |
| `Ctrl+T` | Ipakita ang mga proseso bilang puno ng mga magulang at anak |
| `Ctrl+H` | Ipakita lamang ang sarili mong mga proseso |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | I-sort ayon sa numero, user, estado, load ng CPU, memory, utos |
| `Left`, `Right` | I-scroll ang mahahabang utos |
| `F3` | Ipakita ang mga detalye ng isang proseso |
| `F7` | Magpadala ng signal na pipiliin mo |
| `F8`, `Del` | Tapusin ang proseso, pagkatapos magtanong |
| `Ctrl+R` | Basahin muli ang listahan |

Ang pag-click sa pamagat ng column ay nagso-sort ayon dito. Kapag tinanggihan ang signal dahil sa kakulangan ng pahintulot, inaalok sa iyo na ipadala
ito bilang root.

## Mga service

Inililista ng *Mga utility > Mga service* ang mga service ng system at kinokontrol ang mga ito, sa pamamagitan ng systemd, OpenRC, runit o SysVinit.

![Ang window ng Mga service: pitong unit kasama ang estado nila at kung nagsisimula sila sa boot](shots/services.svg)

| Key | Ano ang ginagawa nito |
|---|---|
| `Enter` | Ipakita ang mga detalye ng isang service |
| `F3` | Ipakita ang log nito, at sundan ito |
| `F4` | I-edit ang configuration nito |
| `F5`, `F6`, `F7` | Simulan, i-restart, i-reload |
| `F8`, `Del` | Ihinto, pagkatapos magtanong |
| `Ctrl+E`, `Ctrl+D` | I-enable at i-disable ang pagsisimula sa boot |
| `Ctrl+U` | Ipakita ang sarili mong mga service |
| `Ctrl+A` | Ipakita ang mga unit ng bawat uri |
| `Ctrl+S` | I-filter ang listahan |
| `Ctrl+R` | Basahin muli ang listahan |

Kadalasang kailangan ng root ang pagbabago ng system service, na inaalok sa iyo.

## System monitor

Ipinapakita ng *Mga utility > System monitor* ang load ng bawat processor, ang memory at swap na ginagamit, at ang mga temperatura
at bilis ng fan na iniuulat ng makina.

![Ang window ng System monitor: isang bar para sa bawat processor, memory at swap, at dalawang temperatura](shots/system-monitor.svg)

## I-edit ang environment

Ipinapakita ng *Mga utility > I-edit ang environment* ang mga environment variable na ibinibigay sa mga programang sinimulan mula sa Navigator, at
hinahayaan kang baguhin ang mga ito.

![Ang Editor ng Environment Variable: ang mga variable sa isang listahan at ang halaga ng nasa ilalim ng cursor](shots/environment.svg)

- Inililista ng *Mga variable* ang mga pangalan. Ang halaga ng nasa ilalim ng cursor ay nasa linyang *Halaga*, kung saan maaari mo
  itong i-edit.
- Binibigyan ng *Palitan ang pangalan* ang variable ng ibang pangalan.
- Nagdaragdag ang *Idugtong* ng bagong variable.
- Inaalis ng *Burahin* ang variable sa ilalim ng cursor.
- Iniingatan ng *OK* ang mga pagbabago; ibinabasura silang lahat ng *Kansela*.

Umaabot ang mga pagbabago sa mga programang sisimulan ng Navigator mula noon: ang external viewer at editor, ang mga utos ng user menu,
at ang shell sa console. Tumatagal ang mga ito hanggang umalis ka sa Navigator.

## Impormasyon ng system

Ipinapakita ng *Mga utility > Impormasyon ng System* kung ano ang makina: ang *Main board* at processor, ang *Mga disk drive*,
ang *Memory*, at sa ilalim ng *Iba pa* ang system, ang kernel nito, ang pangalan ng host at kung gaano na ito katagal na tumatakbo.

![Ang kahon ng Impormasyon ng System: ang main board, ang mga disk, memory at ang system](shots/system-information.svg)

## Kalendaryo

Ipinapakita ng *Mga utility > Kalendaryo* ang isang buwan, na may marka ang ngayon. Sa ilalim ng mga linggo, ang araw sa ilalim ng cursor ay isinusulat
nang buo sa format ng petsa ng mga setting ng [Bansa](settings.md#bansa).

![Ang window ng Kalendaryo na nagpapakita ng Enero 2026](shots/calendar.svg)

| Key | Ano ang ginagawa nito |
|---|---|
| Mga arrow | Lumipat sa bawat araw |
| `PgUp`, `PgDn` | Ang nakaraan at ang susunod na buwan |
| `Ctrl+PgUp`, `Ctrl+PgDn` | Ang nakaraan at ang susunod na taon |
| `M`, `Y` | Pumili ng buwan, o taon, mula sa listahan |
| `T` | Pumunta sa ngayon; gayundin ang button na *Pumunta sa petsa ngayon* |
| `C` | Magpalit sa pagitan ng ibang kalendaryo at ng Gregorian |
| `Esc` | Isara ang kalendaryo |

Ang menu na *Kalendaryo* ay may parehong mga utos at dalawa pa. Ipinapakita ng *Sistema ng kalendaryo* ang buwan sa ibang kalendaryo,
gaya ng Hebrew, Islamic o Persian. Sinasabi ng *Tanaw ng kalendaryo* kung ano ang ipinapakita sa tabi ng buwang Gregorian: ang buwan
nito lamang, ang araw na isinulat nang buo rito sa ilalim ng buwang Gregorian, ang buwan nito kasama ang araw na Gregorian
na isinulat nang buo sa ilalim, o ang dalawang buwan nang magkatabi.

## Talahanayan ng karakter

Ang `Ctrl+B`, o *Mga utility > Talahanayan ng karakter*, ay naghahanap ng karakter at tina-type ito kung nasaan ang cursor.

![Ang kahon ng Talahanayan ng Karakter: ang mga block sa kaliwa, ang mga karakter ng Basic Latin, at ang pangalan at mga code ng napili](shots/character-table.svg)

- Hinahanap ng *Hanapin* ang mga karakter ayon sa pangalan, gaya ng `arrow` o `euro`.
- Pinipili ng listahan sa kaliwa ang pangkat ng mga karakter, at ang linya sa ilalim nito ay sinasala ang mga pangkat ayon sa pangalan.
- Ipinapakita ng grid sa kanan ang pangkat. Ang karakter sa ilalim ng cursor ay inilalarawan sa ibaba.
- Tina-type ng *Isingit* ang karakter, at inilalagay ito ng *Kopyahin* sa clipboard.

Sa terminal na nakatakda sa payak na ASCII na mga karakter, ang talahanayan ay ang *ASCII Chart* ng DOS Navigator: 256 na karakter,
kasama ang code ng nasa ilalim ng cursor sa decimal at hex.

## SmartPad

Ang `Alt+Q`, o *SmartPad* sa menu na `≡`, ay nagbubukas ng notepad na iniingatan mula sa isang sesyon hanggang sa susunod. Sa bawat pagbukas nito,
nagdaragdag ito ng linyang may petsa at oras sa dulo at inilalagay ang cursor sa ilalim nito, kaya nababasa ang pad na parang log.
Isa itong window ng [editor](editor.md), at nagse-save ito mismo kapag isinara mo.

## Ang system menu

Ang menu na `≡`, sa kaliwang dulo ng menu bar, ay may nauukol sa Navigator sa kabuuan.

| Item | Ano ang ginagawa nito |
|---|---|
| *Tungkol* | Ipinapakita ang bersyon, ang lisensya at ang may-akda |
| *Command palette* | Hinahanap ang anumang [utos](windows.md#command-palette) sa pamamagitan ng ilang titik nito |
| *I-refresh ang display* | Iginuguhit muli ang buong screen, sa ibabaw ng iniwan dito ng ibang programa |
| *Pahinga ng screen* | Sinisimulan ngayon ang screen saver |
| *Screen grabber*, `Shift+Alt+Ins` | Kinokopya ang isang parihaba ng screen sa clipboard |
| *User screen*, `Alt+F5` | Ipinapakita ang [console](console.md#ang-console) hanggang may pindutin na key |
| *Output window*, `Ctrl+O` | Itinatabi ang mga window para makapag-type sa console, at ibinabalik ang mga ito |
| *SmartPad*, `Alt+Q` | Binubuksan ang [notepad](#smartpad) |
| *Basurahan on/off* | Ipinapakita o itinatago ang basurahang pinaghuhulugan ng mga file para burahin ang mga ito |
| *Mga laro > Tetris at Pentix*, `Alt+F9` | Binubuksan ang [laro](game.md) |

Ang `Alt+X` ay lumalabas sa Navigator. Nagtatanong muna ito; ang *Huwag nang itanong* sa tanong, o ang *Kumpirmasyon sa pag-exit* sa pahinang
[Mga Kumpirmasyon](settings.md#mga-kumpirmasyon), ay pinapatay ang tanong.
