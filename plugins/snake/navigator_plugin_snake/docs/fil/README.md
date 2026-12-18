# Snake

Gabayan ang isang ahas sa paligid ng field papunta sa pagkain nito. Bawat kagat ay nagpapahaba rito nang isa at
nagbibigay ng iskor; kapag bumangga ito sa pader o sa sarili nito, tapos na ang laro. Piliin ang
`≡ > Mga laro > Snake`.

## Paglalaro

Hinihintay ng laro ang unang arrow key. Pagkatapos, patuloy na tumatakbo ang ahas sa direksiyong huling pinihitan
nito:

| Key | Ano ang ginagawa nito |
|---|---|
| Mga arrow | Lumiko. Itinatago ang dalawang mabilis na liko, kaya gumagana ang masikip na pag-U-turn; hindi pinapansin ang pagliko nang diretsong pabalik |
| `Space`, `F3` | I-pause, o magpatuloy (nagpapatuloy din ang arrow) |
| `F2` | Isang bagong laro |
| `F4` | Ang pinakamatataas na iskor |
| `F5` | Ayusin |
| `Esc` | Isara ang window |

Kusang humihinto ang laro tuwing lilipat ka sa ibang window. Ipinapakita sa itaas ng field ang iskor, ang haba ng
ahas, ang bilis at ang pinakamataas na iskor sa ngayon. Punuin ang buong field at panalo ka.

## Pag-iskor

Ang iskor ng isang kagat ay ang bilis (1 hanggang 9), doble kapag may pader: mas mataas ang iskor ng mas mabibilis at
mas mahihirap na laro.

## Pinakamatataas na iskor

Itinatago ang sampung pinakamagandang laro, magkahiwalay ang may pader at ang wala. Hihingin ang pangalan mo kapag
sapat ang galing ng laro para sa listahan.

## Ayusin

| Pagpipilian | Ano ang ginagawa nito |
|---|---|
| Bilis | 1 (pinakamabagal) hanggang 9 |
| Pader | May pader, tapos ang laro sa gilid ng field. Wala, lumalabas ang ahas sa kabilang gilid (at kalahati ang iskor) |

Nagsisimula ang OK ng bagong laro. Itinatago ang dalawa sa `navigator.ini` sa ilalim ng `[plugin_snake]` (`speed`,
`walls`).
