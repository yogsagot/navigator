# Seva za lugha

Seva ya lugha ni programu inayoelewa lugha moja -- Python, C, Rust, Go, TypeScript na nyinginezo -- na husema
kilicho kibaya katika maandishi wakati yanaandikwa. Wakati *Kihariri > Chaguo > Seva ya lugha* imewashwa, kihariri
hufungua maandishi kwenye seva ya aina ya faili hiyo, huitumia unachoandika, na kuchora mstari chini ya kile seva
inachoripoti. Wakati *Namba za mistari* imewashwa, alama kando ya namba huonyesha mstari: hitilafu, onyo, au dokezo.

Seva pia inajua majina yaliyo kwenye maandishi: kila moja linapofafanuliwa, linapotumika, na ni nini.

| Kitufe | Kinachofanya |
|---|---|
| `Alt+Down` | Nenda kwenye tatizo linalofuata, ukirudi kwa la kwanza; ujumbe wake huonyeshwa ukipita |
| `Alt+Up` | Nenda kwenye lile la kabla |
| `F12` | Nenda mahali ambapo jina lililo kwenye kielekezi linafafanuliwa, ukifungua faili yake ikiwa ni nyingine -- katika mradi (programu-jalizi ya *projects*), kwenye kichupo cha dirisha la mradi; mahali kadhaa hutolewa kwenye kisanduku |
| `Shift+F12` | Kila mahali ambapo jina lililo kwenye kielekezi linatumika, kwenye kisanduku; chagua kimoja ili kwenda huko |
| `Ctrl+Alt+Left` | Rudi mahali ambapo `F12` au rejeleo la mwisho lilichukuliwa; tena kwa lile la kabla |
| `Ctrl+Shift+I` | Seva inachosema kuhusu jina lililo kwenye kielekezi -- aina yake, nyaraka zake -- kando yake, hadi kitufe kinachofuata |
| `Ctrl+Space` | Majina yanayoweza kuwekwa kwenye kielekezi, kwenye kisanduku chini yake; kuandika hupunguza orodha, `Enter` huweka lililochaguliwa mahali pa jina lililoanzishwa. Jina moja tu huingia mara moja |
| `Ctrl+Shift+Space` | Wito ambao kielekezi kiko ndani yake: vigezo vyake, kile kinachoandikwa kikiwa kimetofautishwa |
| `Ctrl+Alt+L` | Panga maandishi kama seva inavyofanya: mwingilio, nafasi tupu, kukatika kwa mistari. Kukiwa na kipande kimewekwa alama, mistari yake pekee, ikiwa seva inaweza |
| `Shift+F6` | Badilisha jina lililo kwenye kielekezi: huuliza jina jipya, kisha kulibadilisha kila mahali linapotumika |
| `Alt+Enter` | Seva inachopendekeza kufanya hapa -- kurekebisha tatizo lililo chini ya kielekezi, kupanga uingizaji -- kwenye kisanduku; chagua kimoja ili kukifanya |

Kile ambacho haya hubadilisha hubadilishwa kwenye kihariri, kamwe si moja kwa moja kwenye diski: faili ambayo
badiliko linaifikia na haiko wazi hufunguliwa katika dirisha lake lenyewe, maandishi yakibadilishwa na kuachwa bila
kuhifadhiwa, ili uweze kuyatazama na kuyahifadhi -- au kuyatendua hapo, hatua moja kwa kila faili. Ukamilishaji
unaohitaji uingizaji huleta pia, katika hatua ileile ya kutendua.

Baadhi yake huja yenyewe unapoandika: baada ya `.` kisanduku cha majina hufunguka, na baada ya `(` vigezo vya wito
huonyeshwa kando ya kielekezi na kukufuata kutoka kimoja hadi kingine unapoandika koma -- ni herufi zipi hufanya hivi
ni chaguo la seva.

Zote ziko kwenye *Kihariri > Seva ya lugha* na, kwa kubofya kulia kwenye maandishi, kwenye *Zana za seva ya lugha*,
pamoja na *Matatizo...* (`Ctrl+Alt+P`), ambayo huorodhesha kila tatizo kwenye kisanduku cha kuchagua kimoja. Kuweka
kipanya kwenye neno lililochorwa mstari chini pia huonyesha ujumbe wake. `Ctrl+Shift+I` na `Ctrl+Shift+Space` hufikia
Navigator tu katika terminal inayozungumza itifaki ya kibodi ya kitty; mahali pengine tumia menyu.

Chaguo hilo limezimwa kwa kihariri kipya; *Seva ya lugha* katika *Chaguo > Mipangilio > Seva ya lugha*
huliwasha kwa kila kimoja. Seva ipi huendeshwa kwa faili ipi ni `lsp.ini`, kando ya `navigator.ini`, ambayo
*Chaguo > Hariri faili ya seva za lugha* hufungua:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Kila sehemu ni [kinyago cha faili](../panels.md#vinyago-vya-faili); ya kwanza inayolingana na faili huchagua seva.
- `command` ni mstari wa amri wa seva. Tupu, au `none`, humaanisha hakuna seva kwa faili hizo.
- `language` ni jina la lugha kama seva zinavyolijua.
- `roots` hutaja faili au folda zinazoashiria folda ya juu ya mradi, zikitafutwa kuanzia folda ya faili kwenda juu.
  Seva huanzishwa mara moja kwa kila mradi na kushirikiwa na kila faili ndani yake, na husimamishwa dakika moja baada
  ya faili yake ya mwisho kufungwa.

Faili hiyo huorodhesha seva za kawaida: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` na `jdtls`. Si sehemu ya Navigator: sakinisha unazotaka. Ile
ambayo haijasakinishwa husemwa mara moja, faili inapoiomba kwa mara ya kwanza. Faili zilizo kwenye diski pekee
ndizo hufunguliwa kwenye seva; faili iliyo kwenye diski ya mbali au kwenye jalada huhaririwa kama awali.
