# Wersiýa gözegçiligi

Wersiýa gözegçiligi plagini Mercurial, Subversion we Jujutsu iş nusgalaryndaky faýllary panellerde, git plagininiň git üçin edişi ýaly, bellik edýär. Iş nusgasynyň katalogynda her üýtgän ýazgy adynyň yzynda `Parametrler > Reňkler` içindäki *VCS* reňklerinde harp alýar:

| Harp | Manysy |
|---|---|
| `M` | Üýtgedilen |
| `A` | Goşulan |
| `D` | Pozulan ýa-da diskde ýok |
| `R` | Ady çalşylan ýa-da başgasy bilen çalşyrylan |
| `U` | Gapma-garşylykda |
| `?` | Yzarlanmaýan (Mercurial we Subversion; Jujutsu her faýly yzarlaýar) |
| `!` | Äsgerilmeýän, sazlamalarda bu soralan bolsa |

Katalog öz aşagynda üýtgän zatlaryň iň güýçli harpyny alýar, şonuň üçin üýtgeşmäni ýokardan aşak yzarlap bilersiňiz.

Harplar panel öz katalogyny okanda fonda `hg status`, `svn status` ýa-da `jj diff --summary` işledilip okalýar: panel olara garaşmaýar, olar birneme soňrak peýda bolýar. Panel her gezek täzeden okalanda (`Ctrl+R`, göçürmeden soň, faýl ýazdyrylanda) olar hem täzeden okalýar. Iş nusgasyna hiç zat ýazylmaýar we serwerden hiç zat soralmaýar: Subversion-yň ýagdaýy diňe iş nusgasynyň özüne degişli. Jujutsu her `jj` buýrugy ýaly ilki iş nusgasynyň üýtgeşmelerini ýazga alýar.

Her görnüşiň buýrugy gurnalan bolmaly (`hg`, `svn`, `jj`); ol bolmasa, şol görnüşiň iş nusgalary ýöne harpsyz görünýär.

## Jujutsu we git bilelikde

`jj git init --colocate` bilen döredilen Jujutsu repozitoriýasy git repozitoriýasy hem bolýar, we ol ýerde git plagininiň harplary görünýär. Plagin şeýle repozitoriýany git-e goýýar; *colocated_jj* goýlan bolsa, Jujutsu-nyň harpy hem git-iňkiniň çep tarapynda görkezilýär.

## Sazlamalar

`navigator.ini` içinde, `[plugin_vcs]` bölüminde:

| Sazlama | Näme edýär |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Her görnüşi açmak ýa-da öçürmek (başda hemmesi açyk) |
| `colocated_jj` | Git-iňki hem bolan repozitoriýada Jujutsu-nyň harplary (başda öçürilen) |
| `show_ignored` | Äsgerilmeýän faýllary `!` bilen bellemek (başda öçürilen: uly iş nusgalarynda haýalrak) |
