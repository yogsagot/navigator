# Udhibiti wa matoleo

Programu-jalizi ya udhibiti wa matoleo huweka alama kwenye faili katika paneli kwa nakala za kazi za Mercurial,
Subversion na Jujutsu, kama programu-jalizi ya git inavyoziwekea alama kwa git. Katika saraka ya nakala ya kazi, kila
kipengee kilichobadilika hupata herufi baada ya jina lake, katika rangi za vipengee vya *VCS* vya `Chaguo > Rangi`:

| Herufi | Maana |
|---|---|
| `M` | Imebadilishwa |
| `A` | Imeongezwa |
| `D` | Imefutwa, au haipo kwenye diski |
| `R` | Imebadilishwa jina, au imebadilishwa kwa nyingine |
| `U` | Iko katika mgongano |
| `?` | Haifuatiliwi (Mercurial na Subversion; Jujutsu hufuatilia kila faili) |
| `!` | Inapuuzwa, inapoombwa hivyo kwenye mipangilio |

Saraka huchukua herufi yenye nguvu zaidi ya kilichobadilika chini yake, kwa hiyo unaweza kufuata badiliko kuanzia juu
kwenda chini.

Herufi husomwa kwa kuendesha `hg status`, `svn status` au `jj diff --summary` chinichini paneli inaposoma saraka yake:
paneli haizisubiri, nazo huonekana muda mfupi baadaye. Husomwa tena kila paneli inaposomwa (`Ctrl+R`, baada ya kunakili,
faili inapohifadhiwa). Hakuna kinachoandikwa kwenye nakala ya kazi, na hakuna kinachoombwa kwa seva: hali ya Subversion
ni ya nakala ya kazi pekee. Jujutsu kwanza hurekodi mabadiliko ya nakala ya kazi, kama inavyofanya kila amri ya `jj`.

Amri ya kila aina lazima iwe imesakinishwa (`hg`, `svn`, `jj`); bila hiyo, nakala za kazi za aina hiyo hazionyeshi
herufi yoyote.

## Jujutsu na git pamoja

Hazina ya Jujutsu iliyotengenezwa kwa `jj git init --colocate` ni hazina ya git pia, na herufi za programu-jalizi ya git
huonekana humo. Programu-jalizi huiachia git hazina kama hiyo isipokuwa *colocated_jj* imewekwa; hapo herufi ya Jujutsu
huonyeshwa pia, upande wa kushoto wa ile ya git.

## Mipangilio

Katika `navigator.ini`, chini ya `[plugin_vcs]`:

| Mpangilio | Kinachofanya |
|---|---|
| `mercurial`, `subversion`, `jujutsu` | Kila aina imewashwa au imezimwa (zote zimewashwa mwanzoni) |
| `colocated_jj` | Herufi za Jujutsu katika hazina ambayo pia ni ya git (imezimwa mwanzoni) |
| `show_ignored` | Weka alama `!` kwenye faili zinazopuuzwa (imezimwa mwanzoni: ni polepole zaidi katika nakala kubwa za kazi) |
