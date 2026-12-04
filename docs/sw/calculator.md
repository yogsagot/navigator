# Kikokotoo

`Ctrl+F6`, au *Vifaa > Kikokotoo*, hufungua kikokotoo. Unaandika mfano wa hesabu kwenye mstari, na thamani yake
hukokotolewa unapoandika. `Enter` huikokotoa: usemi huingia kwenye historia ya mstari na thamani hubaki imeteuliwa,
hivyo tarakimu huanza hesabu mpya na kiendeshaji huendelea kutoka kwenye thamani.

![Sura Rahisi ya kikokotoo, yenye usemi kwenye mstari wake na thamani chini yake](shots/calculator.svg)

## Sura nne

Kikokotoo kina sura nne, zinazochaguliwa kutoka ukanda ulio juu yake, kutoka menyu ya *Kikokotoo*, au kwa kubonyeza
`Ctrl+F6` tena ili kwenda kwa inayofuata. Hukumbuka sura uliyotumia mara ya mwisho.

- *Rahisi* ni kikokotoo cha mfukoni: tarakimu na shughuli nne.
- *Asili* huonyesha thamani katika namna tano kwa wakati mmoja: desimali, heksadesimali, binari, oktali na nukuu ya kisayansi.
- *Kisayansi* huongeza vitendakazi, chaguo la kipimo cha pembe, kumbukumbu na jibu la mwisho.
- *Upangaji programu* hufanya kazi kwa namba nzima za ukubwa uliochaguliwa, katika misingi minne.

Katika *Rahisi*, *Kisayansi* na *Upangaji programu*, kibodi ya vitufe iliyo chini ya mstari huandika ndani yake, kama
kibodi inavyofanya. Kitufe cha kitendakazi hufunika namba iliyo kabla ya kielekezi: `9` kisha `√` hutoa `SQRT(9)`.

## Semi

| Unachoandika | Maana yake |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Namba |
| `$FF`, `0FFh`, `0x1F` | Namba za heksadesimali |
| `101b`, `0b101` | Namba za binari |
| `17o` | Namba ya oktali |
| `+`, `-`, `*`, `/` | Shughuli nne |
| `^` | Kipeo: `2^10` |
| `%` | Baki ya kugawanya namba mbili nzima |
| `&`, `\|`, `\`, `~` | Bitwise na, au, au ya kipekee, na si |
| `<<`, `>>` | Mhamisho |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Ulinganisho, unaotoa 1 au 0 |
| `&&`, `\|\|` | Na, au ya kweli mbili |
| `(`, `)` | Mabano |
| `PI` | Namba π |

Herufi kubwa na ndogo ni sawa. Kuzidisha na kugawanya hutangulia kuongeza na kutoa, na kipeo hutangulia vyote.

Vitendakazi ni `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (mraba), `SQRT` (kipeo mraba), `LN`, `LG`
(logariti kwa msingi kumi), `EXP`, `SIGN`, na `IF(condition, a, b)`, ambayo ni `a` hali ikiwa kweli
na `b` vinginevyo.

## Asili

![Sura Asili: usemi 2*(3+4) na thamani yake 14 katika desimali, heksadesimali, binari, oktali na namna ya kipeo, huku Nakili: ikichagua ipi inanakiliwa](shots/calculator-classic.svg)

Mistari mitano huonyesha thamani katika kila namna; namba isiyo nzima huonyesha sehemu yake nzima katika heksadesimali,
binari na oktali.

- *Kokotoa* hukokotoa usemi, kama `Enter` inavyofanya.
- *Nakili:* huchagua namna, na *Nakili* huweka thamani kwenye ubao wa kunakili katika namna hiyo.
- *Funga* hufunga kikokotoo.

## Kisayansi

![Sura Kisayansi: sqrt(2)*sin(45) iliyokokotolewa kwa digrii kuwa 1, pamoja na Deg, Rad na Grad na vitufe vya vitendakazi](shots/calculator-scientific.svg)

- *Deg*, *Rad* na *Grad* huchagua kipimo ambacho vitendakazi vya trigonometria huchukua na kutoa.
- Vitendakazi zaidi: `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, na `!` baada ya namba kwa faktoria yake. `E` ni namba e.
- `ANS`, au kitufe cha *Ans*, ni thamani ya mwisho iliyokokotolewa.
- Vitufe vya kumbukumbu: *MS* huhifadhi thamani, *MR* huirudisha, *M+* na *M−* huongeza juu yake na kutoa kutoka kwake, na *MC*
  huifuta.
- *2nd* na *hyp* hubadilisha kile ambacho vitufe vya vitendakazi huandika: vitendakazi kinyume, na vya haipabolia.

## Upangaji programu

![Sura Upangaji programu: 255*3+1 ikionyeshwa kama 2FE, 766, 1 376 na 10 1111 1110 katika misingi minne, ukubwa wa neno, Lenye alama, na vitufe vya tarakimu za heksi na shughuli za biti](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* na *BIN* huchagua msingi unaoandikia namba. Thamani huonyeshwa katika yote manne.
- *QWORD*, *DWORD*, *WORD* na *BYTE* huchagua ukubwa wa namba: biti 64, 32, 16 au 8. Matokeo yasiyotosha
  hukatwa hadi ukubwa huo.
- *Lenye alama* husoma namba kama yenye alama. Isipoteuliwa, haiwi hasi kamwe.
- Kugawanya hutoa namba nzima.
- Shughuli pia zinaweza kuandikwa kama maneno: `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` na `ROR`.
- *Vitufe vya kugeuza biti*, katika menyu ya *Kikokotoo*, huonyesha biti 64 badala ya vitufe. Kubofya au `Space`
  hubadilisha biti.

## Vitufe

| Kitufe | Kinachofanya |
|---|---|
| `Enter` | Kokotoa |
| `Ctrl+F6` | Sura inayofuata |
| `Ctrl+1` hadi `Ctrl+4` | Rahisi, Asili, Kisayansi, Upangaji programu, ambapo terminali hutuma vitufe hivi |
| `Down` kwenye mstari | Historia ya semi |
| `Esc` | Hufunga kikokotoo |
