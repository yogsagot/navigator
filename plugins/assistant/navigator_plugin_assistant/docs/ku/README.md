# Alîkar

Pêveka alîkar ji Claude, modela zekaya çêkirî ya Anthropic, dixwaze ku pelan rave bike, ji bo tiştê ku hûn diyar
dikin fermanek şêlê binivîse, û peyamên commitê binivîse. Ew tenê gava ku hûn yek ji fermanên wê hilbijêrin tiştekî
dişîne, û berî daxwaza yekem a danişînê dibêje ka ew ê çi bişîne.

Kilîteke API ya Anthropic ji Claude Console (`console.anthropic.com`) pêwîst e. Wê di `Vebijark > Mîheng > Alîkar` de
bi *Kilîta API...* an jî di guhêrbara jîngehê `ANTHROPIC_API_KEY` de saz bikin. Heke amûra rêza fermanê ya Anthropic
têketî be (`ant auth login`), gava ku kilît nehatibe sazkirin ew tê bikaranîn. Daxwaz li ser hesabê kilîtê têne
fatûrekirin.

## Ferman

| Ferman | Li ku | Çi dike |
|---|---|---|
| *Vê pelê rave bike* | `Amûr > Pêvek > Alîkar`, menuya klîka rast a pelekê (di bin *Pêvek* de) | Pelê di bin nîşankerê de dişîne û ravekirina Claude di nîşanderê de vedike: pel çi ye, çawa hatiye avakirin, çi tê de berçav e |
| *Vê pelê kurt bike* | Heman | Kakila pelê di çend hevokan de û xalên wê yên sereke |
| *Ferman ji ravekirinê...* | `Amûr > Pêvek > Alîkar` | Dipirse ka divê ferman çi bike, û fermana ku Claude dinivîse bi notekê ku dibêje ew çi dike dixe rêza fermanê. **Ew nayê xebitandin**: wê bixwînin, heke hewce be biguherînin, û `Enter` bi xwe bitikînin |
| *Peyamê pêşniyar bike (Alîkar)...* | Paceya commitê ya pêveka git, menuya `Ambara Git` | Tiştê stagekirî (`git diff --cached`) dişîne û peyama ku Claude dinivîse dixe rêza peyamê. Berî ku commit bikin wê sererast bikin |

Bersivên *Rave bike* û *Kurt bike* rûpelên Markdown in, di peldanka cache ya Navigator de têne hilanîn, ji ber vê yekê
hûn dikarin wan dîsa ji `Dîroka dîtina pelan` vekin.

## Çi tê şandin

- *Rave bike* û *Kurt bike*: navê pelê û nivîsa wê. Ji bo pelekî ji sînorê di mîhengan de mezintir (di destpêkê de
  256 KiB) tê pirsîn: hûn dikarin beşa wê ya pêşîn bişînin an tiştekî neşînin. Pelên binary nayên şandin.
- *Ferman ji ravekirinê*: tiştê ku we nivîsand, rêça peldanka panela çalak, navê şêla we û yê pergala xebitandinê ya
  we. Ne navên pelan û ne naveroka pelan.
- *Peyamê pêşniyar bike*: guhertinên stagekirî, heta heman sînorî.

Daxwaza yekem a her danişîneke Navigator berî şandinê dipirse, û dibêje çi tê şandin û kîjan model. Gava Navigator
dest pê dike, gava peldankek tê rêzkirin an gava hûn li pelekî dinêrin, tiştek nayê şandin.

Gava model bersivdanê red dike, ji we re tê gotin. Bi Opus û Sonnet re, daxwaz alternatîfa aliyê servera Anthropic
hildigire: heke modelek ji ber sedemên ewlehiyê red bike, di heman daxwazê de li şûna wê modeleke din a ku Anthropic
hildibijêre bersiv dide.

## Mîheng

`Vebijark > Mîheng > Alîkar`:

| Mîheng | Çi dike |
|---|---|
| *Model* | Claude Opus 5.5 (ya herî jêhatî, di destpêkê de), Sonnet 5.5 (zûtir, bi nîvê bihayê) an Haiku 5.5 (ya herî zû û herî erzan) |
| *Hewl* | Model berî bersivdanê çiqas difikire. Di destpêkê de *Navîn*; *Zêde* hêdîtir e û bihatir e, *Kêm* zûtir e |
| *Herî zêde ji pelê tê şandin* | Sînor bi KiB, ku li ser wê derbarê pelekî de tê pirsîn |
| *Berî daxwaza yekem a danişînê bipirse* | Girtî be, tiştek nayê pirsîn heya ku pelek pir mezin nebe |
| *Kilîta API...* | Kilîtê saz dike; gava *Di kilîtdankê de tomar bike* nîşankirî be ew di kilîtdanka sermaseyê de tê hilanîn, wekî din di `navigator.ini` de wekî nivîsa sade. Kilîteke vala wê radike. Rêza li kêleka wê dibêje kilîta di bikaranînê de ji ku tê |
