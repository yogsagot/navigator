# Web share

Nagpapadala ang web share plugin ng mga file sa isang telepono, tablet o ibang computer sa parehong network, nang walang kable, cloud o app: inaalok ng Navigator ang mga file sa isang pansamantalang web page, at binubuksan ito ng kabilang device sa pag-scan ng isang QR code.

## Pagbabahagi

Pumili ng mga file (at mga direktoryo) at piliin ang `Mga Utility > Mga plugin > Web share...`, o ang *Ibahagi sa network...* sa right-click menu (sa ilalim ng *Mga Plugin*). Magbubukas ang isang window na may:

- isang QR code: i-scan ito gamit ang camera ng telepono para mabuksan ang page;
- ang address, na ita-type sa browser ng ibang computer (inilalagay ito ng *Kopyahin ang URL* sa clipboard);
- kung ilang beses nang may na-download, sa pamagat at sa tabi ng address.

Inililista ng page ang ibinabahagi: bawat file para i-download, bawat direktoryo bilang zip ng laman nito, at, kapag higit sa isa, ang lahat bilang iisang zip. Isara ang window, o pindutin ang *Ihinto*, para tapusin ang pagbabahagi; natatapos din ito kapag nagsara ang Navigator. Maaari kang magpatuloy sa pagtatrabaho sa Navigator habang nagbabahagi ito.

## Ang mabuting malaman tungkol sa seguridad

- May random na code ang address. Ang device na wala nito — o may maling code — ay tumatanggap ng *not found*, at wala nang iba pang inaalok kailanman: ang pinili mo lamang, hindi kailanman ang ibang file ng computer. Ang isang link sa loob ng ibinabahaging direktoryo na humahantong palabas nito ay hindi isinasama sa zip nito.
- Sa lokal na network lamang ang pagbabahagi, at tumatagal lamang ito habang bukas ang window nito.
- Plain HTTP ang page, hindi HTTPS: sinumang nasa parehong network na makakita ng address ay maaaring kumuha ng mga file. Gamitin ito sa network na pinagkakatiwalaan mo (sa bahay, hindi sa Wi-Fi ng isang café).
- Maaaring hadlangan ng firewall sa computer na ito ang ibang device: payagan ang port na nakikita sa address, o magtakda ng nakapirming port (tingnan sa ibaba) at payagan iyon.

## Pagtanggap ng mga file

Kapag naka-on ang `allow_upload`, mayroon ding *Send files here* (Ipadala rito ang mga file) ang page: napupunta ang mga file na ipinadala mula sa telepono sa direktoryo ng panel, sa sarili nilang pangalan (nilalagyan ng numero kapag may gumagamit na ng pangalan), at walang isa man na lalampas sa limitasyon. Naka-off sa simula.

## Mga setting

Sa `navigator.ini`, sa ilalim ng `[plugin_share]`:

| Setting | Ano ang ginagawa |
|---|---|
| `allow_upload` | Tumatanggap ang page ng mga file na ipinapadala rito (naka-off sa simula) |
| `max_upload_mib` | Ang pinakamalaking file na maaaring ipadala, sa MiB (2048) |
| `address` | Ang address na pagbabahagian; kapag walang laman, ang address ng computer na ito sa lokal na network |
| `port` | Ang port; 0 (sa simula), alinmang bakante |

Kailangan ng QR code ang Python package na `segno`; kung wala ito, ang address lamang ang ipinapakita ng window.
