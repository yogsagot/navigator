# Seifai

Seifų papildinys atveria šifruotus seifus skydelyje: įvedate slaptažodį, ir skydelis parodo viduje esančius failus,
iššifruotus, kad su jais dirbtumėte kaip su bet kuriuo katalogu. Užrakinus seifą, jis vėl uždaromas.

| Rūšis | Kas yra seifas | Ko reikia |
|---|---|---|
| gocryptfs | Katalogas, kuriame yra `gocryptfs.conf` | `gocryptfs` ir FUSE |
| CryFS | Katalogas, kuriame yra `cryfs.config` | `cryfs` ir FUSE |
| VeraCrypt | Tomo failas `.hc` (arba TrueCrypt `.tc`) | `veracrypt` ir teisė prijungti (jos prašoma per sudo) |

Rūšis, kurios programa neįdiegta, nurodo, ką įdiegti.

## Atvėrimas

- `Enter` ant seifo `gocryptfs.conf` ar `cryfs.config` arba ant VeraCrypt tomo.
- `Diskas > Papildiniai > Šifruoti seifai > Atverti seifą...`: seifas po žymekliu arba seifo katalogas, kuriame yra
  skydelis.
- *Atverti seifą...* seifo kontekstiniame meniu (skyriuje *Papildiniai*).

Slaptažodžio klausiama dialogo lange (dar kartą, jei jis buvo neteisingas), ir jis perduodamas įrankiui slaptai: jis
niekada nepasirodo komandų eilutėje, kurią galėtų matyti kiti naudotojai. Seifas atveriamas privačiame Navigator
kataloge, ir skydelis pereina ten. Atverti seifai rodomi `Alt+F1`/`Alt+F2` sąraše.

## Užrakinimas

`Diskas > Papildiniai > Šifruoti seifai > Užrakinti seifą` užrakina seifą, kuriame yra skydelis (arba klausia, kurį,
kai atverti keli), o *Užrakinti visus* užrakina visus. Kiekvienas skydelis seifo viduje pirmiau grįžta į katalogą,
kuriame yra seifas, kad niekas jo nelaikytų atverto; seifas, trumpam dar užimtas, bandomas dar kartą.

Kai Navigator baigia darbą, jo atverti seifai užrakinami. Seifas, kurį paliko atvertą neįprastai pasibaigęs seansas,
sutvarkomas kitą kartą paleidus.

## Nustatymai

Faile `navigator.ini`, skyriuje `[plugin_vaults]`:

| Nustatymas | Ką daro |
|---|---|
| `enter_opens_vault` | `Enter` ant seifo konfigūracijos failo ar tomo atveria seifą (iš pradžių įjungtas); išjungus `Enter` atveria jį kaip bet kurį failą |
| `lock_on_exit` | Užrakinti atvertus seifus, kai Navigator baigia darbą (iš pradžių įjungtas) |
