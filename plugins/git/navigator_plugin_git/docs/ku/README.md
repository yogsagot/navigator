# Git

Pêveka git git tîne Navigator: di panelan de rewşa her pelê û şax, û amûrên git ên PyCharm -- dîroka depoyê bi şaxên
wê, paceyek ji bo stagekirin û commitkirina guhertinan, û qutiya şaxan. Ew li ser wê depoyê dixebite ku panela çalak
tê de ye, û fermana `git` bi xwe dimeşîne, ji ber vê yekê ji bilî git a sazkirî tiştek din jê re ne lazim e.

| Ferman | Bişkojk | Çi vedike |
|---|---|---|
| `Amûr > Pêvek > Git > Tomar` | `Ctrl+Shift+G` | [Tomar](#tomar) |
| `Amûr > Pêvek > Git > Commit...` | `Alt+Shift+G` | [Paceya commitê](#paceya-commitê) |
| `Amûr > Pêvek > Git > Şax...` | `Ctrl+Shift+B` | [Şax](#şax) |

Bişkojkek ku pêvekek din an girêdanên bişkojkan ên we yên xwe berê bi kar tînin vala tê hiştin; `Vebijark > Veavakirin >
Girêdanên bişkojkan` bişkojkên paceyan di bin *Tomara Git* û *Git commit* de rêz dike. Li derveyî depoyekê ferman gewr
dibin, û menu sedemê dibêje. Di menuya klîka rast a pelekê de di panelê de (di bin *Pêvek* de) *Git: dîroka vê pelê*
heye, ku Tomara tenê wê pelê vedike.

## Tomar

Şax li milê çepê ne: *Hemû şax*, ya niha (*HEAD*), yên herêmî, yên dûr li gorî depoya dûr, û etîket. `Enter` li ser
yekê dîroka wê nîşan dide.

Commit li milê rastê ne, ya herî nû pêşî, her yek bi grafa commitan, şax û etîketên li ser wê, mijar, nivîskar, dîrok û
haşa kurt. Nivîsandin diçe rêza *Parzûn* a li jor wan, ku tenê commitên ku mijar, nivîskar an haşa wan her peyva
nivîsandî dihewîne dihêle. Tomar bi qasî ku `Vebijark > Mîheng > Git` dibêje commitan dixwîne (di destpêkê de 1000).

Di bin commitan de ya li bin nîşankerê (haş, nivîskar, dîrok û tevahiya peyamê) û pelên ku wê guhertine hene. `Enter`
an `F3` li ser pelekê wê li kêleka guhertoya wê ya berî commitê nîşan dide.

| Bişkojk | Çi dike |
|---|---|
| `Tab`, `Shift+Tab` | Di navbera şax, commit û pelan de bigere |
| `Enter` | Li ser şaxekê, dîroka wê nîşan bide; li ser commitekê, here pelên wê; li ser pelekê, guhertinên wê nîşan bide |
| `F3` | Pela li bin nîşankerê li kêleka guhertoya wê ya berî commitê |
| `Ctrl+A` | Dîroka hemû şaxan |
| `Ctrl+R` | Depoyê dîsa bixwîne |
| `Esc` | Paceyê bigire |

## Paceya commitê

Guhertinên dara xebatê, di bin *Nakokî*, *Stagekirî*, *Guhertin* û *Neşopandî* de, her pel bi wê tîpa ku panel didinê:
`M` guherî, `A` lêzêdekirî, `D` jêbirî, `R` navguherî, `?` neşopandî, `U` di nakokiyê de. Pelek ku hem di ya stagekirî
de hem jî piştî wê hatiye guhertin du caran tê rêzkirin.

| Bişkojk | Çi dike |
|---|---|
| `Space`, `Ins` | Pela li bin nîşankerê stage bike, an heke stagekirî be ji stageê derxe; li ser sernivîsa komekê, tevahiya komê. Stagekirina pelekê di nakokiyê de wê wekî çareserkirî nîşan dike |
| `Gray +`, `Gray -` | Hemû guhertinan stage bike, hemûyan ji stageê derxe |
| `Enter`, `F3` | Pel li kêleka guhertoya wê ya din: pela stagekirî li kêleka ya HEAD, yên din li kêleka ya stagekirî |
| `F4` | Pelê biguherîne |
| `Ctrl+Enter` | Commit bike |
| `Ctrl+R` | Dara xebatê dîsa bixwîne |

Peyamê di rêza *Peyam* de binivîse, an tevahiya wê di edîtora Navigator de bi *Peyam* binivîse: li wir tomar bike, û
pace wê paş ve distîne. Ji bo ku li şûna çêkirina commitek nû commita dawî biguherînî, *Rast bike* nîşan bike; wê demê
peyamek vala bi peyama commita dawî tê dagirtin. *Commit* gewr e heta ku tiştek stagekirî be û peyamek hebe. *Vegerîne*
piştî pirsînê guhertinên pela li bin nîşankerê (an yên komek tevahî, li ser sernivîsa wê) paş ve vedigerîne; pelên ku
git naşopîne dest lê nayê dayîn.

Her gava ku Navigator pelekê tomar dike an kopîkirin, guhestin an jêbirinê diqedîne, pace dara xebatê dîsa dixwîne.

Pêvekên din dikarin rêyên nivîsandina peyamê li menuya *Git* a paceyê zêde bikin: *Peyamê pêşniyar bike (Alîkar)* ya
pêveka alîkar ji tiştê stagekirî peyamekê dinivîse.

## Şax

Qutiyek ji şaxan: sernavê wê ya niha ye, paşê *Şaxa nû*, *Etîket an revîzyonê checkout bike*, şaxên herêmî û yên dûr.
Hilbijartina şaxekê tiştên ku mirov dikare pê bike vedike:

- *Checkout* derbasî wê dibe. Şaxeke dûr wekî şaxeke herêmî ya nû ku wê dişopîne tê checkoutkirin.
- *Şaxa nû ji* şaxeke ku ji wir dest pê dike çêdike û derbasî wê dibe.
- *Bi ya niha re têkel bike* wê bi şaxa niha re têkel dike. Dema ku têkelkirin li ser nakokiyan raweste, qutiyek vê
  dibêje: wan çareser bike, pelan di paceya commitê de stage bike û commit bike.
- *Navê biguherîne* navê şaxeke herêmî diguherîne.
- *Jê bibe* piştî pirsînê şaxeke herêmî jê dibe. Şaxek ku commitên wê li ser tu şaxeke din tune ne tenê piştî pirsa
  duyemîn tê jêbirin.

Dema ku git red dike (mînak, guhertinên di dara xebatê de ku checkout dê li ser wan binivîse), peyama wê ya xwe tê
nîşandan. Piştî her guhertinê, panel û paceyên vekirî yên pêvekê depoyê dîsa dixwînin.

## Rewş di panelan de

Di dara xebatê ya git de her pel û peldankek ku panel rêz dike bi tîpekê diqede, bi rengên tomarên *VCS* ên
`Vebijark > Reng`:

| Tîp | Wate |
|---|---|
| `M` | Guherî |
| `A` | Lêzêdekirî (stagekirî) |
| `D` | Jêbirî |
| `R` | Navguherî an kopîkirî |
| `?` | Neşopandî |
| `!` | Paşguhkirî |
| `U` | Netêkelkirî: nakokiyek ku divê çareser bibe |

Peldank tîpa herî xurt a tiştên ku di binê wê de hatine guhertin digire (`U`, paşê `M`, `D`, `R`, `A`, `?`); pelek
paşguhkirî tiştekî li ser peldanka xwe nabêje. Sernavê panelê navê şaxê dide, bi wê yekê ku ew çiqas li pêş û li paş
upstreama xwe ye (`main ↑2↓1`; HEAD a veqetandî commita xwe nîşan dide), û şîreta sernavê heman tiştî bi peyvan
dibêje. Şax berî ku rê ewqas kurt bibe ku neyê xwendin cih vala dike.

Git piştî her rêzkirinê, li ser xeta pêvekê ya xwe tê xwendin, ji ber vê yekê `git status` a hêdî tu carî panelê
nagire. Dema ku *Panelan xweber nû bike* vekirî be (`Vebijark > Rêveberê pelan > Rêk bixe`), `git add` an `git commit`
ku li derveyî Navigator hatiye kirin yekser tê dîtin. Tenê dîska herêmî tê xwendin, tu carî arşîvek an
rêzkirineke *Lê bigere:* nayê xwendin.

## Mîheng

`Vebijark > Mîheng > Git`:

| Mîheng | Çi dike |
|---|---|
| *Commitên ku carekê tên xwendin* | Tomar çend commitan dixwîne |
| *Grafa commitan xêz bike* | Grafa li kêleka mijaran |
| *Tomarê li ser hemû şaxan veke* | Tomar bi dîroka hemû şaxan dest pê dike, an na bi şaxa niha |
| *Rewşa Git* | Tîpa her pelê û şax di panelan de ([Rewş di panelan de](#rewş-di-panelan-de)) |
