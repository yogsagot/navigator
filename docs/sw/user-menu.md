# Menyu ya mtumiaji na uhusishaji wa faili

## Menyu ya mtumiaji

`F2` hufungua menyu ya amri zako mwenyewe. Navigator hutafuta faili iitwayo `.navigator-menu.ini` katika folda ya
paneli na katika kila folda iliyo juu yake; hiyo ndiyo menyu ya *eneo*. Ikiwa hakuna, hutumia ile ya *jumla*,
`menu.ini` katika folda ya usanidi ya Navigator.

![Menyu ya mtumiaji inayokuja na Navigator: amri nne na menyu ndogo tano](shots/user-menu.svg)

Ndani ya menyu, `F2` hubadilisha kati ya menyu ya eneo na ya jumla, na `F4` hufungua ile inayoonyeshwa katika kihariri.
*Chaguo > Ufafanuzi wa menyu ya jumla* na *Ufafanuzi wa menyu ya eneo* pia huzihariri.

### Kuandika menyu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` ni kipengee. Mistari yenye nafasi mwanzoni chini yake ni amri zaidi za kipengee hicho hicho.
- `[Name]` huanza menyu ndogo, na `[Name/Inner]` menyu ndogo ndani yake.
- Mstari wenye `-` pekee ni kitenganishi.
- `~` kabla ya herufi huifanya kuwa kitufe cha mkato cha kipengee. Maelezo yanayoanza na `F1` hadi `F12` na nafasi huchaguliwa
  kwa kitufe hicho.

Hizi zinawakilisha faili iliyo chini ya kielekezi katika paneli inayotumika:

| Unaandika | Inakuwa |
|---|---|
| `!` | Jina bila kiendelezi chake |
| `.!` | Kiendelezi, pamoja na nukta yake |
| `!.!` | Jina zima |
| `!\` | Folda, ikiishia na `/` |
| `!/` | Folda, bila `/` ya mwisho |
| `!!` | `!` |

Hizo hizo kwa `$` badala ya `!` zinawakilisha faili iliyo kwenye paneli nyingine, kwa hiyo andika `$$` kwa `$` yako mwenyewe. `%1` ni faili inayoorodhesha majina
yaliyowekwa alama ya paneli inayotumika, na `%2` ya paneli nyingine.

`%3` hadi `%9` ni maneno unayoulizwa kipengee kinapoendeshwa. Mstari `<Title` hupa swali kichwa, na
`<=text` hujaza jibu la kuanzia.

Majina hunukuliwa kwa ajili ya ganda pale yanapohitajika, kwa hiyo usiyaweke ndani ya nukuu. Amri huendeshwa katika
ganda la kiweko, kana kwamba umeziandika wewe.

## Uhusishaji wa faili

Faili tano zaidi katika folda ya usanidi husema kila aina ya faili hushughulikiwaje. Kila moja ina sehemu kwa kila
kinyago cha faili.

| Faili | Inaamua nini | Inahaririwa kutoka |
|---|---|---|
| `extensions.ini` | Kile `Enter` huendesha kwa faili | *Chaguo > Hariri faili ya viendelezi* |
| `viewers.ini` | Kile `F3` huendesha badala ya kitazamaji | *Chaguo > Vitazamaji* |
| `editors.ini` | Kile `F4` huendesha badala ya kihariri | *Chaguo > Vihariri* |
| `quickrun.ini` | Kile `Ctrl+Shift+F1` hadi `Ctrl+Shift+F10` huendesha | *Chaguo > Hariri faili ya uendeshaji wa haraka* |
| `highlight.ini` | Jinsi kihariri na kitazamaji vinavyopaka faili rangi, na chaguo za kihariri kwa ajili yake | *Chaguo > Hariri faili ya uangaziaji* |

`Alt+F3` hutumia kitazamaji cha Navigator chenyewe kila wakati. `Alt+F4` hutumia programu ya `editors.ini` wakati `F4` hutumia kihariri
cha Navigator, na kinyume chake; tazama [kihariri](editor.md#kufungua-faili). Kila faili huandikwa pamoja na mifano
Navigator inapoanza mara ya kwanza. `highlight.ini` imeelezwa chini ya [Uangaziaji wa
sintaksia](editor.md#uangaziaji-wa-sintaksia).
