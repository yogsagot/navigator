# Mines

Ang larong minefield: may mga cell sa field na nagtatago ng mina. Buksan ang bawat cell na hindi mina; sinasabi ng
cell na binuksan mo kung ilang mina ang nakadikit dito. Kapag nagbukas ka ng mina, talo ang laro. Piliin ang
`≡ > Mga laro > Mines`.

## Paglalaro

Hindi kailanman mina ang una mong cell, at nagbubukas ito ng lugar na pagsisimulan. Binubuksan din ng cell na walang
minang nakapaligid ang mga katabi nito. Lagyan ng flag ang cell na sigurado ka; ipinapakita ng counter sa itaas ng
field ang natitirang mina, bawas ang mga flag mo.

| Mouse | Ano ang ginagawa nito |
|---|---|
| Kaliwang button | Binubuksan ang cell. Sa isang bukas na numerong nailagay na ang lahat ng flag, binubuksan ang lahat ng iba pang cell sa paligid nito |
| Kanang button | Nilalagyan ng flag ang cell; muli, question mark (tingnan ang Ayusin); muli, wala |
| Gitnang button | Binubuksan ang paligid ng isang bukas na numero, gaya ng ginagawa ng kaliwang button dito |

| Key | Ano ang ginagawa nito |
|---|---|
| Mga arrow, `Home`, `End`, `PgUp`, `PgDn` | Inililipat ang cursor |
| `Space`, `Enter` | Buksan ang cell, o ang paligid ng isang bukas na numero |
| `F`, `Ins` | Flag, question mark, wala |
| `F2` | Isang bagong laro |
| `F4` | Ang pinakamabilis na oras |
| `F5` | Ayusin |
| `Esc` | Isara ang window |

Nagsisimula ang orasan sa unang cell at humihinto habang nasa ibang window ka.

## Pinakamabilis na oras

Itinatago ang sampung pinakamabilis na oras para sa bawat field. Hihingin ang pangalan mo kapag sapat ang bilis ng
oras para sa listahan.

## Ayusin

| Pagpipilian | Ano ang ginagawa nito |
|---|---|
| Field | Baguhan (9 × 9, 10 mina), Katamtaman (16 × 16, 40 mina), Expert (30 × 16, 99 mina), o Custom |
| Lapad, Taas, Mina | Ang custom na field: 5 hanggang 30 ang lapad, 5 hanggang 16 ang taas, kahit isang mina at isang bakanteng cell |
| Mga question mark | Nagiging question mark ang flag sa ikalawang right-click; kapag naka-off, inaalis nito ang flag |

Nagsisimula ang OK ng bagong laro. Itinatago ang mga ito sa `navigator.ini` sa ilalim ng `[plugin_mines]`.
