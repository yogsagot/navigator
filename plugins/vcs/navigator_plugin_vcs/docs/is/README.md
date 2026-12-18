# Útgáfustjórn

Útgáfustjórnarviðbótin merkir skrár á spjöldunum fyrir vinnueintök Mercurial, Subversion og Jujutsu, á sama hátt og
git-viðbótin merkir þær fyrir git. Í möppu vinnueintaks fær hver breytt færsla staf á eftir nafni sínu, í litum
*VCS*-færslnanna í `Valkostir > Litir`:

| Stafur | Merking |
|---|---|
| `M` | Breytt |
| `A` | Bætt við |
| `D` | Eytt, eða vantar á diskinn |
| `R` | Endurnefnd, eða skipt út |
| `U` | Í árekstri |
| `?` | Ekki rakin (Mercurial og Subversion; Jujutsu rekur hverja skrá) |
| `!` | Hunsuð, þegar beðið er um það í stillingunum |

Mappa fær sterkasta stafinn af því sem er breytt undir henni, svo að þú getur rakið breytingu ofan frá og niður.

Stafirnir eru lesnir með því að keyra `hg status`, `svn status` eða `jj diff --summary` í bakgrunni þegar spjaldið les
möppuna sína: spjaldið bíður ekki eftir þeim, og þeir birtast andartaki síðar. Þeir eru lesnir aftur í hvert sinn sem
spjaldið er lesið aftur (`Ctrl+R`, eftir afritun, þegar skrá er vistuð). Ekkert er skrifað í vinnueintakið og ekkert
er beðið um frá þjóni: staða Subversion er vinnueintaksins eins. Jujutsu skráir fyrst breytingar vinnueintaksins, eins
og hver `jj`-skipun gerir.

Skipunin fyrir hverja tegund verður að vera uppsett (`hg`, `svn`, `jj`); án hennar sýna vinnueintök þeirrar tegundar
einfaldlega enga stafi.

## Jujutsu og git saman

Jujutsu-geymsla sem gerð er með `jj git init --colocate` er líka git-geymsla, og stafir git-viðbótarinnar birtast þar.
Viðbótin lætur git eftir slíka geymslu nema *colocated_jj* sé stillt; þá er stafur Jujutsu líka sýndur, vinstra megin
við staf git.

## Stillingar

Í `navigator.ini`, undir `[plugin_vcs]`:

| Stilling | Hvað hún gerir |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Hver tegund á eða af (allar á í byrjun) |
| `colocated_jj` | Stafir Jujutsu í geymslu sem er líka git-geymsla (af í byrjun) |
| `show_ignored` | Merkja hunsaðar skrár með `!` (af í byrjun: það er hægara í stórum vinnueintökum) |
