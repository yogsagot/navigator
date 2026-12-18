# Kase

Pêveka kaseyan kaseyên şîfrekirî di panelekê de vedike: tu şîfreyê didî, û panel pelên hundir, deşîfrekirî, nîşan
dide, da ku tu wekî her peldankekê bi wan re bixebitî. Kilîtkirina kaseyê wê dîsa digire.

| Cure | Kase çi ye | Pêdivî |
|---|---|---|
| gocryptfs | Peldankek ku `gocryptfs.conf` tê de ye | `gocryptfs` û FUSE |
| CryFS | Peldankek ku `cryfs.config` tê de ye | `cryfs` û FUSE |
| VeraCrypt | Pelekî cildê, `.hc` (an `.tc` ya TrueCrypt) | `veracrypt`, û destûra girêdanê (wê bi sudo dixwaze) |

Cureyek ku bernameya wê ne sazkirî be dibêje ka çi divê were sazkirin.

## Vekirin

- `Enter` li ser `gocryptfs.conf` an `cryfs.config` ya kaseyekê, an li ser cildeke VeraCrypt.
- `Dîsk > Pêvek > Kaseyên şîfrekirî > Kaseyê veke...`: kaseya di bin nîşankerê de, an peldanka kaseyê ya ku panel tê
  de ye.
- *Kaseyê veke...* di menuya klîka rast a kaseyekê de (di bin *Pêvek* de).

Şîfre di qutiyeke diyalogê de tê pirsîn (dîsa, heke çewt bû) û bi awayekî taybet radestî amûrê tê kirin: ew qet li ser
rêzeke fermanê ku bikarhênerên din dikarin bibînin xuya nabe. Kase di peldankeke taybet a Navigator de tê vekirin, û
panel diçe wir. Kaseyên vekirî di lîsteya `Alt+F1`/`Alt+F2` de têne rêzkirin.

## Kilîtkirin

`Dîsk > Pêvek > Kaseyên şîfrekirî > Kaseyê kilît bike` kaseya ku panel tê de ye kilît dike (an jî dipirse kîjan, dema
ku çend vekirî bin), û *Hemûyan kilît bike* hemû kaseyan kilît dike. Her panela di hundirê kaseyê de pêşî vedigere wê
peldanka ku kase tê de ye, da ku tiştek wê vekirî negire; kaseyek ku hîn ji bo demekê mijûl e dîsa tê ceribandin.

Dema ku Navigator diqede, kaseyên ku wî vekirine têne kilîtkirin. Kaseyek ku danişîneke bi awayê asayî bi dawî nebûyî
vekirî hiştiye, di destpêka din de tê rêkxistin.

## Mîheng

Di `navigator.ini` de, di beşa `[plugin_vaults]` de:

| Mîheng | Çi dike |
|---|---|
| `enter_opens_vault` | `Enter` li ser pelê veavakirinê an cilda kaseyekê kaseyê vedike (di destpêkê de vekirî); girtî be, `Enter` wê wekî her pelekî vedike |
| `lock_on_exit` | Dema ku Navigator diqede, kaseyên vekirî kilît bike (di destpêkê de vekirî) |
