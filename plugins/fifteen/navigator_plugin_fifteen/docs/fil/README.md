# Palaisipang labinlima

Ang sliding tile puzzle: mga may-numerong tile sa isang parisukat na may isang puwang, na kailangang i-slide pabalik
sa ayos, ang 1 sa kaliwang itaas at ang puwang sa kanang ibaba. Piliin ang `≡ > Mga laro > Palaisipang labinlima`.

## Paglalaro

- Isini-slide ng isang arrow key sa puwang ang tile na katabi nito: inililipat ng `Left` pakaliwa ang tile na nasa
  kanan ng puwang.
- Isini-slide ng pag-click sa alinmang tile sa row o column ng puwang ang tile na iyon at ang mga tile sa pagitan
  nito at ng puwang, tig-iisang puwesto.
- Iginuguhit sa ibang kulay ang tile na nasa tamang puwesto na.

Ipinapakita sa itaas ng board ang mga galaw at ang oras. Nagsisimula ang orasan sa unang galaw at humihinto habang
nasa ibang window ka. Malulutas ang bawat pagkakabalasa.

| Key | Ano ang ginagawa nito |
|---|---|
| `F2` | Isang bagong laro |
| `F4` | Ang pinakamatataas na iskor |
| `F5` | Ayusin |
| `Esc` | Isara ang window |

Nasa menu na *Laro* ng window at sa right-click menu nito rin ang mga ito.

## Pinakamatataas na iskor

Itinatago ang sampung pinakamahusay na laro para sa bawat laki ng board: nauuna ang may pinakakaunting galaw, katabi
ang oras. Hihingin ang pangalan mo kapag sapat ang galing ng laro para sa listahan.

## Ayusin

Ang laki ng board: 3 × 3 (walong tile), 4 × 4 (ang klasikong labinlima), 5 × 5 o 6 × 6. Nagsisimula ang OK ng bagong
laro sa laking iyon. Itinatago ito sa `navigator.ini` bilang `size` sa ilalim ng `[plugin_fifteen]`.
