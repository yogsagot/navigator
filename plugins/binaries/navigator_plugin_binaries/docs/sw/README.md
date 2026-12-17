# Binari

Programu-jalizi ya binaries huonyesha faili tekelezi au maktaba ni nini. `F3` juu yake huifungua kama mti, kama vile
`F3` inavyoonyesha data ya faili ya JSON: fungua tawi kwa `Enter` au `Right`, tafuta kwa `F7`, nakili thamani kwa
`Ctrl+Shift+C`. `Shift+F3` hubadilisha kwenda kwenye baiti za faili, na `Alt+F3` huonyesha baiti tangu mwanzo.

Faili hutambuliwa kwa baiti zake za kwanza, si kwa jina lake, kwa hivyo hata programu isiyo na kiendelezi hufunguka:

| Aina | Inatoka wapi |
|---|---|
| ELF | Linux, mifumo ya BSD na mifumo mingine mingi ya Unix: programu, maktaba za `.so`, vitu vya `.o`, moduli za kerneli |
| PE | Windows na EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS na iOS, pamoja na faili za ulimwengu wote zenye usanifu kadhaa |

## Mti una nini

- **Faili**: njia, ukubwa na aina.
- **Kichwa**: biti 32 au 64, mpangilio wa baiti, kichakataji, aina (programu, maktaba, kitu), sehemu ya kuingilia.
  Kwa ELF, pia kifasiri cha programu (kiunganishi kinachobadilika).
- **Vichwa vya programu**, **Sehemu** (ELF, PE), **Amri za kupakia** na **Segimenti** (Mach-O): kila sehemu iko wapi
  ndani ya faili na ndani ya kumbukumbu.
- **Inayobadilika** (ELF): maktaba inazohitaji, soname yake yenyewe na njia zake za utafutaji.
- **Maktaba zinazohitajika**: kila maktaba inayopakia, na mahali ingepatikana kwenye kompyuta hii, au *haikupatikana*.
  Kwa ELF hivi ndivyo kiunganishi kinachobadilika kingefanya: njia za utafutaji, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` na saraka chaguo-msingi, ikichukua tu maktaba ya kichakataji na ukubwa uleule. **Maktaba zote
  zinazopakiwa** hufuata pia mahitaji ya maktaba zenyewe, kama `ldd` inavyofanya, bila kuendesha chochote. Kwa faili ya
  Windows hutafutwa tu kwenye saraka yake yenyewe.
- **Alama**, **Alama zinazobadilika** (ELF, Mach-O), **Uingizaji** na **Uhamishaji** (PE): kila jina, aina yake na
  anwani yake, au *haijafafanuliwa* wakati maktaba nyingine inaitoa.
- **Mifuatano**: vipande vya maandishi yanayosomeka ndani ya faili, kama `strings` inavyovipata, kila kimoja chini ya
  nafasi yake.
- **Matatizo**: kisichoweza kusomwa, wakati faili imeharibika au imekatika. Kilichoweza kusomwa bado huonyeshwa.

Faili kubwa husomwa chini ya kisanduku cha *Inasoma faili*, ambacho `Esc` hughairi. Ni faili zilizo kwenye diski tu
zinazosomwa hivi; kwenye hifadhi nyingine `F3` huonyesha baiti.

Menyu ya kubofya kulia ya paneli (chini ya *Programu-jalizi*) ina *Taarifa za binari* kwenye faili tekelezi au
maktaba, inayofungua mti hata wakati `F3` imewekwa kuonyesha baiti.

## Mipangilio

`Chaguo > Mipangilio > Binari`:

| Mpangilio | Unafanya nini |
|---|---|
| *F3 hufungua taarifa za faili tekelezi* | Ukizimwa, `F3` huonyesha baiti za binari kama inavyofanya kwa faili yoyote; menyu ya kubofya kulia (chini ya *Programu-jalizi*) bado hufungua mti |
| *Mfuatano mfupi zaidi* | Idadi ndogo zaidi ya herufi mfululizo zinazohesabiwa kuwa mfuatano (mwanzoni 6) |
| *Mifuatano mingi zaidi kuorodheshwa* | Idadi kubwa zaidi ya mifuatano ambayo mti unashika (mwanzoni 50000); 0 haiorodheshi yoyote na husoma haraka zaidi |
