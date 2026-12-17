# Cron

Cron osagarriak ordenagailu honetan programazio baten arabera exekutatzen den guztia leiho bakarrean erakusten du:
zure crontab-a, sistemaren crontab-ak (`/etc/crontab` eta `/etc/cron.d`) eta systemd-ren tenporizadoreak, sistemarenak
eta zureak.

## Leihoa

`Tresnak > Osagarriak > Cron lanak eta tenporizadoreak...` aukerak irekitzen du. Errenkada bakoitza lan bat edo
tenporizadore bat da, eta lehenik hurrengo exekutatuko dena:

| Zutabea | Zer erakusten duen |
|---|---|
| *Hurrengoa* | Noiz exekutatuko den hurrengoz, programaziotik kalkulatuta (tenporizadore batentzat, systemd-k dioen bezala); `@reboot` abioan exekutatzen den lan batentzat |
| *Programazioa* | Cron-en programazioa (`*/15 * * * *`, `@daily`), edo *tenporizadorea* |
| *Erab.* | Nor bezala exekutatzen den |
| *Nondik* | `crontab` zureentzat, sistemaren fitxategiaren izena, edo tenporizadorearen unitatea (*(zurea)* zureentzat) |
| *Komandoa* | Zer exekutatzen den, edo tenporizadore batek abiarazten duen zerbitzua |

Errenkada baten argibideak dio noiz exekutatu zen tenporizadore bat azkenekoz, eta zein fitxategiren zein lerrotan
dagoen lan bat. Bere programazioaren arabera berriro exekutatuko ez den lana itzalita ageri da. `Ctrl+R` dena berriro
irakurtzen du.

## Teklak

| Tekla | Zer egiten duen |
|---|---|
| `F4`, `Enter` | *Editatu*: zure crontab-a, edo lana dagoen sistemaren fitxategia, Navigator-en editorean |
| `Ins` | *Berria*: zure crontab-a editorean, lan bat nola idazten den azaltzen duen lerro batekin |
| `F3` | *Egunkaria*: tenporizadore baten zerbitzuaren egunkaria, ikustailean jarraituta (cron-ek bere lanen irteera sistemaren egunkarian idazten du, edo posta bidez bidaltzen du) |
| `F5` | *Exekutatu orain*: tenporizadore baten zerbitzua orain abiarazten da; cron lan baten komandoa komando-lerroan jartzen da, zuk irakurri eta exekuta dezazun |

## Zure crontab-a editatzea

Zure lanetako batean `F4` sakatuta (edo `Ins`) zure crontab-a editorean irekitzen da. Gordetzean (`F2`), `crontab`
bidez instalatzen da, eta leihoak berriro irakurtzen du. Cron-ek baztertzen badu -- programazio batean akats bat --,
cron-ek esandakoa erakusten da eta ez da ezer aldatzen: zuzendu lerroa eta gorde berriro.

Sistemaren crontab-ak dauden bezala irekitzen dira; haiek gordetzeko root behar da, eta editoreak eskaintzen du (*Root
gisa*). Tenporizadorea systemd unitate bat da: editatu `Tresnak > Osagarriak > Zerbitzuak` aukeran (`F4`).
