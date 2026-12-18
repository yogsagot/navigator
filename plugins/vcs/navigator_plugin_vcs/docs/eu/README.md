# Bertsio-kontrola

Bertsio-kontrolaren osagarriak Mercurial, Subversion eta Jujutsu lan-kopietako fitxategiak markatzen ditu paneletan, git
osagarriak git-erako markatzen dituen bezala. Lan-kopia bateko karpeta batean, aldatutako sarrera bakoitzak letra bat
hartzen du bere izenaren ondoren, `Aukerak > Koloreak` aukerako *VCS* sarreren koloreekin:

| Letra | Esanahia |
|---|---|
| `M` | Aldatua |
| `A` | Gehitua |
| `D` | Ezabatua, edo diskotik falta dena |
| `R` | Berrizendatua, edo ordezkatua |
| `U` | Gatazkan |
| `?` | Jarraitu gabea (Mercurial eta Subversion; Jujutsuk fitxategi guztien jarraipena egiten du) |
| `!` | Ezikusia, ezarpenetan hala eskatzen denean |

Karpeta batek bere azpian aldatutakoaren letrarik indartsuena hartzen du, beraz aldaketa bat goitik behera jarrai
dezakezu.

Letrak `hg status`, `svn status` edo `jj diff --summary` atzeko planoan exekutatuz irakurtzen dira, panelak bere karpeta
irakurtzen duenean: panelak ez ditu itxaroten, eta une bat geroago agertzen dira. Panela irakurtzen den bakoitzean
berriro irakurtzen dira (`Ctrl+R`, kopia baten ondoren, fitxategi bat gordetzen denean). Ez da ezer idazten lan-kopian,
eta ez zaio ezer eskatzen inolako zerbitzariri: Subversion-en egoera lan-kopiarena bakarrik da. Jujutsuk lehenik
lan-kopiaren aldaketak erregistratzen ditu, `jj` komando guztiek egiten duten bezala.

Mota bakoitzaren komandoak instalatuta egon behar du (`hg`, `svn`, `jj`); hura gabe, mota horretako lan-kopiek ez dute
letrarik erakusten, besterik gabe.

## Jujutsu eta git batera

`jj git init --colocate` komandoarekin sortutako Jujutsu biltegi bat git biltegia ere bada, eta git osagarriaren
letrak erakusten dira han. Osagarriak git-en esku uzten du halako biltegi bat, *colocated_jj* aktibatuta ez badago
behintzat: orduan Jujutsuren letra ere erakusten da, git-enaren ezkerrean.

## Ezarpenak

`navigator.ini` fitxategian, `[plugin_vcs]` atalean:

| Ezarpena | Zer egiten du |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Mota bakoitza aktibatuta edo desaktibatuta (hasieran denak aktibatuta) |
| `colocated_jj` | Jujutsuren letrak git-ena ere baden biltegi batean (hasieran desaktibatuta) |
| `show_ignored` | Ezikusitako fitxategiak `!` letrarekin markatzen ditu (hasieran desaktibatuta: motelagoa da lan-kopia handietan) |
