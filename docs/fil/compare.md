# Paghahambing

## Ihambing ang mga direktoryo

Inihahambing ng *Panel > Ihambing ang mga direktoryo* ang mga file ng dalawang panel ayon sa pangalan.

![Ang Compare directories box: ang ihahambing, at ang gagawin sa mga file na magkaiba](shots/compare-directories.svg)

- Pinipili ng *Ihambing ang laki*, *Ihambing ang oras*, *Ihambing ang attribute* at *Ihambing ang nilalaman* kung
  ano ang magpapasya na magkapareho ang dalawang file na magkapangalan. Ang *Ihambing ang nilalaman* lamang ang
  nagbabasa ng mga file, at mas matagal ito.
- Minamarkahan ng *Piliin*, sa bawat panel, ang mga file na walang katugma sa kabila. Ang pagkopya ng mga
  markadong file sa kabila ay nag-a-update sa kabilang direktoryo.
- Inaalisan naman ng *Alisin sa pagpili* ng marka ang mga file na iyon.
- Inihahambing ng *Window, recursive* ang mga direktoryo kasama ang lahat ng nasa loob, at binubuksan ang window ng
  Synchronize.

## I-sync

Inililista ng window ng Synchronize ang bawat file na nasa isang panig lamang o magkaiba, na nasa kaliwa ang
direktoryo ng kaliwang panel. May aksyon ang bawat hanay: kopyahin pakanan, kopyahin pakaliwa, burahin, o laktawan.
Nagmumungkahi ang window ng isa, at binabago ito ng menu na *I-sync* para sa hanay sa ilalim ng cursor o para sa
lahat ng hanay nang sabay.

![Ang window ng Synchronize: tatlong file na magkaiba, bawat isa na may direksyong pagkokopyahan, at ang mga laki at petsa sa magkabilang panig](shots/synchronize.svg)

- Isinasagawa ng *I-sync*, `F5`, ang mga aksyon, pagkatapos magtanong.
- Ipinapakita ng *Ihambing ang mga file*, `Enter` o `F3`, ang dalawang file ng hanay nang magkatabi.
- Binabasa muli ng *Ihambing muli*, `Ctrl+R`, ang dalawang direktoryo.
- Pinipili ng *Ipakita ang kaliwa lamang*, *Ipakita ang kanan lamang*, *Ipakita ang magkaiba* at *Ipakita ang
  pareho* kung aling mga hanay ang nakalista.
- Inililista ng *Tanaw na puno*, `Ctrl+T`, ang mga hanay bilang puno ng mga direktoryo.
- Itinatakda ng *Mga opsyon* kung paano inihahambing ang mga file, at ang [file mask](panels.md#mga-mask-ng-file) kung
  aling mga file ang titingnan.

### Mga opsyon

Itinatakda ng *Mga opsyon* sa window ng Synchronize kung ano ang inihahambing at paano. Inihahambing muli ng *OK* ang
dalawang direktoryo.

- Pinipili ng *Mask ng file* ang mga file na titingnan; ang walang laman ay naghahambing ng lahat. Pinaghihiwalay
  ng `;` ang mga pattern. Ang `-` bago ang pattern ay nag-iiwan sa mga file nito, at ang `/` pagkatapos ng isa ay
  nagpapangalan ng mga direktoryo: `*.py;-.git/`.
- Sinasabi ng *Pareho ang mga oras* kung gaano kalapit dapat ang dalawang oras: *Eksakto, hanggang segundo*, *Sa
  loob ng 2 segundo (FAT)*, o *Sa loob ng isang minuto (FTP)*.
- Itinuturing ding pareho ng *O eksaktong isang oras ang pagitan* ang mga oras na isang oras ang pagitan, na
  nangyayari sa FAT disk sa pagbabago ng daylight saving.
- Ang *Asymmetric: kopya ng kaliwa ang kanan* ay nagmumungkahing burahin ang nasa kanang panig lamang, at kopyahin
  pakanan ang bawat file na magkaiba, alinman ang mas bago.

## Ihambing ang mga file

Ipinapakita ng *File > Ihambing ang mga file* ang dalawang file nang magkatabi na may marka ang mga pagkakaiba. Kinukuha
nito ang dalawang markadong file ng aktibong panel. Kung walang markado, kinukuha nito ang file sa ilalim ng cursor
at ang file na kapareho ng pangalan sa kabilang panel, o, kung walang ganoong pangalan, ang file sa ilalim ng cursor
ng kabilang panel.

![Dalawang bersyon ng isang file nang magkatabi, may marka ang mga binago at idinagdag na linya](shots/compare-files.svg)
