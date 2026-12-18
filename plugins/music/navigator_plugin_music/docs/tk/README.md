# Aýdym

Aýdym plagini aýdymlaryňyzyň teglerini okaýar -- MP3, FLAC, Ogg, Opus, M4A we beýlekiler --, olary panellerde
görkezýär, aýdymlara olar boýunça at berýär we olary düzedýär.

## Panellerde

*Sütünleri sazlamak* penjiresinde (`Alt+K`) jikme-jik görnüş üçin *Ýerine ýetiriji*, *Albom*, *Ady*, *Trek* (`3/12`) we
*Uzynlyk* (`3:45`) sütünleri bar, başda hemmesi öçürilen. `Alt+B` (tertip) *albom we trek boýunça* tertibini berýär:
albomyň ýerine ýetirijisi, albom, disk we trek boýunça, albom nähili çalynýan bolsa şeýle.

Aýdymlar diňe şu sütünleriň biri görkezilende ýa-da panel albom boýunça tertiplenende okalýar, şonuň üçin olary
ulanmaýan bukjaňyz hiç zat sarp etmeýär.

## Tegler boýunça at bermek

Aýdymlary belläň we `Gurallar > Plaginler > Aýdym tegleri > Tegler boýunça at bermek...` saýlaň (ol
`Faýl > At üýtgetmek gurallary` içinde hem bar). Ol köp faýlyň adyny üýtgetmek gutusyny (`Alt+A`) açýar, her aýdymyň
tegleri at maskasynyň meýdanlary bolýar, başda `[F:track] - [F:title]` bolýar: `track01.mp3` faýly
`01 - Hells Bells.mp3` bolýar. Maskany isleýşiňiz ýaly üýtgediň:

| Meýdan | Näme goýýar |
|---|---|
| `[F:artist]`, `[F:albumartist]` | Ýerine ýetiriji, albomyň ýerine ýetirijisi |
| `[F:album]`, `[F:title]`, `[F:genre]` | Albom, aýdymyň ady, onuň žanry |
| `[F:track]`, `[F:disc]` | Trekiň belgisi, iki sifr giňliginde (`03`); diskiň belgisi |
| `[F:year]` | Ýyl |

Tegdäki `/` (`AC/DC`) `_` bolýar, tegi bolmadyk aýdym bolsa şol meýdany boş goýýar. Gutunyň edýän hemme zady bar:
her täze adyň deslapky görnüşi, barlaglar we `Ctrl+Z`.

## Tegleri düzetmek

`Gurallar > Plaginler > Aýdym tegleri > Tegleri düzetmek...` ýa-da aýdymyň sag düwme menýusyndaky
*Aýdym: tegleri düzetmek...* (*Plaginler* bölüminde) adyny, ýerine ýetirijini, albomy, albomyň ýerine ýetirijisini,
ýyly, treki, diski we žanry görkezýär. Birnäçe aýdym bellenen bolsa, meýdan olaryň hemmesinde bar bolany görkezýär,
olar tapawutlanýan ýerinde bolsa boş bolýar: diňe siziň üýtgeden meýdanlaryňyz ýazylýar, bellenen her aýdyma.
Olaryň hemmesinde bar bolan meýdany boşatmak şol tegi aýyrýar.

Aýdymlar aýratyn akymda ýazylýar, köp bolsa ýerine ýetiriliş gutusy bilen. `Faýl > Yzyna al` (`Ctrl+Z`) köne
tegleri yzyna goýýar.

Plagine `mutagen` Python bukjasy gerek; ol bolmasa buýruklar çal reňkde bolýar we muny aýdýar.
