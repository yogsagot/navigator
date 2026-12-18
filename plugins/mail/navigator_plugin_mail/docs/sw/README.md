# Barua pepe

Programu-jalizi ya mail hufungua faili za barua pepe kama Navigator inavyofungua zip: `Enter` kwenye `.eml` (ujumbe
mmoja) au `.mbox` (sanduku la barua lenye jumbe nyingi) huingia ndani yake. Tazama kilichomo kwa `F3`, na unakili
viambatisho kwenda kwenye paneli nyingine kwa `F5`. Hakuna kitu ndani kinachoweza kubadilishwa.

## Kilichomo ndani

`.mbox` huwa na folda moja kwa kila ujumbe, zilizopewa namba kwa mpangilio zilivyo kwenye faili, pamoja na tarehe na
mada: `12 2026-12-01 Ankara ya Novemba`. `.eml` huwa na faili hizo hizo moja kwa moja.

| Faili | Ni nini |
|---|---|
| `message.txt` | Unatoka kwa nani na kwenda kwa nani, tarehe na mada, kisha maandishi ya ujumbe |
| `message.html` | Toleo la HTML la ujumbe, ukiwa nalo (`F3` hulionyesha likiwa limepangiliwa) |
| `message.eml` | Ujumbe kama ulivyo kwenye faili, pamoja na vichwa vyote |
| Kila kiambatisho | Kwa jina lake lenyewe. Viambatisho viwili vyenye jina moja hupewa namba (`data (2).csv`); kisicho na jina huitwa `attachment-N` |
| Ujumbe uliosambazwa | Kama `Subject.eml`, ambao `Enter` nao huingia ndani yake |

## Faili nyingine za barua pepe

Faili ya barua pepe isiyo na mojawapo ya viendelezi hivi (`Inbox` ya Thunderbird, faili moja ya Maildir) hufunguliwa
kwa `Ctrl+PgDn` (`Faili > Jalada > Fungua jalada`) juu yake.

Sanduku kubwa la barua husomwa mara moja linapofunguliwa, chini ya kisanduku ambacho `Esc` hukisimamisha.

## Mipangilio

`[plugin_mail] enter_opens_mail` katika `navigator.ini` (imewashwa mwanzoni): ikizimwa, `Enter` kwenye `.eml` au
`.mbox` huifungua kama faili nyingine yoyote, katika programu yako ya barua pepe; `Ctrl+PgDn` bado huingia ndani.
Mabadiliko yanatumika kuanzia uzinduzi unaofuata.
