# Klondike solitaire

Ang larong solitaire para sa iisang manlalaro. Piliin ang `≡ > Mga laro > Klondike solitaire`.

## Ang mga patakaran

Idini-deal ang deck sa pitong column, nakaharap pataas ang huling card ng bawat isa; ang natitira ang stock, sa
kaliwang itaas. Iakyat ang lahat ng 52 card sa apat na foundation, sa kanang itaas: nagsisimula ang bawat isa sa
isang Alas at pataas na binubuo sa iisang suit hanggang sa Hari.

- Sa mga column, inilalagay ang isang card sa card na mas mataas nang isa at nasa kabilang kulay (pulang 7 sa itim
  na 8). Sabay na gumagalaw ang isang sunod-sunod na binuo nang ganoon.
- Hari lang ang tinatanggap ng walang lamang column (kasama ang anumang nakabuo rito).
- Kapag inalis ang mga nakaharap-pataas na card ng isang column, bumabaligtad pataas ang card sa ilalim nila.
- Nagdi-deal ang stock sa waste sa tabi nito, isang card bawat kuha o tatlo (tingnan ang Ayusin); ang pinakaibabaw
  na card lang ng waste ang malalaro. Kapag naubos ang stock, binabawi nito ang waste at muling nagdi-deal.

## Paglalaro

Gamit ang mouse: i-click ang isang card para damputin ito, kasama ang mga card na nakapatong dito; i-click ang isang
pile para ilapag ang mga ito roon. Kumukuha ng card ang pag-click sa stock. Ipinapadala ng double click ang card sa
foundation nito.

| Key | Ano ang ginagawa nito |
|---|---|
| `Left`, `Right` | Inililipat ang cursor mula pile hanggang pile |
| `1`–`7` | Pumunta sa column na iyon |
| `Up`, `Down` | Sa isang column, ang card na dadamputin (at kasama nito ang mga nasa ibaba nito) |
| `Enter` | Damputin, o ilapag sa pile ng cursor |
| `Esc` | Ibalik ang dinampot mo (kung walang dinampot: isara ang window) |
| `Space` | Kumuha mula sa stock |
| `F`, `Ins` | Ipadala ang card ng cursor sa foundation nito |
| `Ctrl+Z`, `Alt+Backspace` | I-undo |
| `F3` | Laruin ang natitira: kapag nakaharap pataas na ang bawat card, kusang aakyat ang lahat ng natitira |
| `F2` | Isang bagong deal |
| `F4` | Ang mga resulta |
| `F5` | Ayusin |

Ipinapakita sa dilaw ang dinampot mo. Tinutupi sa iisang card ang mga nakaharap-pababang card ng isang column, at
nakasulat dito ang bilang nila. Ipinapakita sa itaas ng mesa ang mga galaw at ang oras; nagsisimula ang orasan sa
una mong galaw at humihinto habang nasa ibang window ka.

## Rekord

Para sa bawat paraan ng pagkuha: ang mga deal na nilaro at napanalunan, ang pinakamabilis na panalo at ang panalong
may pinakakaunting galaw. Itinuturing na nilaro ang isang deal kapag nakagawa ka na ng galaw rito.

## Ayusin

*Kumuha*: *Isang card bawat kuha* o *Tatlong card bawat kuha (mahirap)*. Muling nagdi-deal ang OK. Itinatago ito sa
`navigator.ini` bilang `draw` sa ilalim ng `[plugin_klondike]`.
