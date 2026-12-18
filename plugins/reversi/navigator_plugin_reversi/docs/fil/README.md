# Reversi

Isang board game para sa dalawang panig, madilim at maliwanag. Makipaglaro sa computer, o sa ibang tao sa iisang
keyboard. Piliin ang `≡ > Mga laro > Reversi`.

## Ang mga patakaran

Bawat galaw ay naglalagay ng disc na kulay mo sa isang bakanteng parisukat para maipit nito ang isang tuwid na hanay
(pahalang, patayo o pahilis) ng mga disc ng kabilang panig sa pagitan nito at ng isa pang disc mo. Bumabaligtad sa
kulay mo ang bawat naipit na disc. Unang gumagalaw ang Madilim. Pumapasa ang panig na walang magagawang galaw; kapag
wala nang makagalaw sa dalawang panig, tapos na ang laro at panalo ang panig na mas maraming disc.

## Paglalaro

May maliit na tuldok ang mga parisukat na puwede mong galawan.

| Key | Ano ang ginagawa nito |
|---|---|
| Mga arrow | Inililipat ang cursor |
| `Enter`, `Space` | Maglaro sa parisukat ng cursor |
| `Ctrl+Z`, `Alt+Backspace` | I-undo: laban sa computer, pabalik sa huli mong galaw |
| `F2` | Isang bagong laro |
| `F4` | Ang rekord mo laban sa computer |
| `F5` | Ayusin |
| `Esc` | Isara ang window |

Naglalaro sa isang parisukat ang pag-click dito. Binibilang sa itaas ng board ang mga disc ng bawat panig. Sa ilalim
nito, sinasabi ng window kung kanino ang galaw, saang parisukat naglaro ang computer, kailan pumasa ang isang panig,
at kung sino ang nanalo. Ipinapakita sa ibang kulay ang huling galaw ng computer.

## Rekord

Itinatago para sa bawat lakas ang mga larong napanalunan, natalo at tinabla mo laban sa computer.

## Ayusin

| Pagpipilian | Ano ang ginagawa nito |
|---|---|
| Kalaban | Ang computer, o Ibang tao (nagsasalitan kayo sa keyboard) |
| Lakas | Madali (tumitingin nang isang galaw sa unahan, at hindi laging tama), Normal (tatlong galaw sa unahan), Malakas (nag-iisip nang hanggang isang segundo bawat galaw, hanggang saan man nito kayang abutin) |
| Ikaw ay | Madilim, na unang gumagalaw, o Maliwanag |

Nagsisimula ang OK ng bagong laro. Itinatago ang mga ito sa `navigator.ini` sa ilalim ng `[plugin_reversi]`.
