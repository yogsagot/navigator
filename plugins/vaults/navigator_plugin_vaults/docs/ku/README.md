# Kasa

Pêveka kasayan kasayên şîfrekirî di panelekê de vedike: tu şîfreyê didî, û panel pelên hundir, deşîfrekirî, nîşan
dide, da ku tu wekî her peldankekê bi wan re bixebitî. Kilîtkirina kasayê wê dîsa digire.

| Cure | Kasa çi ye | Pêdivî |
|---|---|---|
| gocryptfs | Peldankek ku `gocryptfs.conf` tê de ye | `gocryptfs` û FUSE |
| CryFS | Peldankek ku `cryfs.config` tê de ye | `cryfs` û FUSE |
| VeraCrypt | Pelekî cildê, `.hc` (an `.tc` ya TrueCrypt) | `veracrypt`, û destûra girêdanê (wê bi sudo dixwaze) |

Cureyek ku bernameya wê ne sazkirî be dibêje ka çi divê were sazkirin.

## Vekirin

- `Enter` li ser `gocryptfs.conf` an `cryfs.config` ya kasayekê, an li ser cildeke VeraCrypt.
- `Dîsk > Pêvek > Kasayên şîfrekirî > Kasayê veke...`: kasaya di bin nîşankerê de, an peldanka kasayê ya ku panel tê
  de ye.
- *Kasayê veke...* di menuya klîka rast a kasayekê de (di bin *Pêvek* de).

Şîfre di qutiyeke diyalogê de tê pirsîn (dîsa, heke çewt bû) û bi awayekî taybet radestî amûrê tê kirin: ew qet li ser
rêzeke fermanê ku bikarhênerên din dikarin bibînin xuya nabe. Kasa di peldankeke taybet a Navigator de tê vekirin, û
panel diçe wir. Kasayên vekirî di lîsteya `Alt+F1`/`Alt+F2` de têne rêzkirin.

## Kilîtkirin

`Dîsk > Pêvek > Kasayên şîfrekirî > Kasayê kilît bike` kasaya ku panel tê de ye kilît dike (an jî dipirse kîjan, dema
ku çend vekirî bin), û *Hemûyan kilît bike* hemû kasayan kilît dike. Her panela di hundirê kasayê de pêşî vedigere wê
peldanka ku kasa tê de ye, da ku tiştek wê vekirî negire; kasayek ku hîn ji bo demekê mijûl e dîsa tê ceribandin.

Dema ku Navigator diqede, kasayên ku wî vekirine têne kilîtkirin. Kasayek ku danişîneke bi awayê asayî bi dawî nebûyî
vekirî hiştiye, di destpêka din de tê rêkxistin.

## Mîheng

Di `navigator.ini` de, di beşa `[plugin_vaults]` de:

| Mîheng | Çi dike |
|---|---|
| `enter_opens_vault` | `Enter` li ser pelê veavakirinê an cilda kasayekê kasayê vedike (di destpêkê de vekirî); girtî be, `Enter` wê wekî her pelekî vedike |
| `lock_on_exit` | Dema ku Navigator diqede, kasayên vekirî kilît bike (di destpêkê de vekirî) |
