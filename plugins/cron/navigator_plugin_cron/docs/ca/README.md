# Cron

El connector cron mostra en una sola finestra tot el que s'executa segons una planificació en aquest ordinador: el
vostre propi crontab, els crontabs del sistema (`/etc/crontab` i `/etc/cron.d`) i els temporitzadors de systemd, els
del sistema i els vostres.

## La finestra

`Utilitats > Connectors > Tasques cron i temporitzadors...` l'obre. Cada fila és una tasca o un temporitzador, amb el
que s'executarà abans al principi:

| Columna | Què mostra |
|---|---|
| *Següent* | Quan s'executarà la propera vegada, calculat a partir de la planificació (per a un temporitzador, tal com diu systemd); `@reboot` per a una tasca que s'executa en arrencar |
| *Planificació* | La planificació de cron (`*/15 * * * *`, `@daily`), o *temporitzador* |
| *Usuari* | Com a quin usuari s'executa |
| *Origen* | `crontab` per a les vostres, el nom del fitxer del sistema, o la unitat del temporitzador (*(vostra)* per als vostres) |
| *Ordre* | Què s'executa, o el servei que inicia un temporitzador |

El consell d'eina d'una fila diu quan es va executar per última vegada un temporitzador, i en quina línia de quin
fitxer és una tasca. Una tasca que ja no s'executarà més segons la seva planificació apareix atenuada. `Ctrl+R` ho torna
a llegir tot.

## Tecles

| Tecla | Què fa |
|---|---|
| `F4`, `Enter` | *Edita*: el vostre crontab, o el fitxer del sistema on és la tasca, a l'editor de Navigator |
| `Ins` | *Nou*: el vostre crontab a l'editor, amb una línia que explica com s'escriu una tasca |
| `F3` | *Registre*: el diari del servei d'un temporitzador, seguit al visualitzador (cron escriu la sortida de les seves tasques al registre del sistema, o l'envia per correu) |
| `F5` | *Executa ara*: el servei d'un temporitzador s'inicia ara mateix; l'ordre d'una tasca cron es posa a la línia d'ordres perquè la llegiu i l'executeu |

## Editar el vostre crontab

`F4` sobre una de les vostres tasques (o `Ins`) obre el vostre crontab a l'editor. Quan el deseu (`F2`), s'instal·la
amb `crontab` i la finestra el torna a llegir. Si cron el rebutja -- un error en una planificació --, es mostra el que
ha dit cron i no canvia res: corregiu la línia i torneu a desar.

Els crontabs del sistema s'obren tal com són; desar-los requereix root, que l'editor ofereix (*Com a root*). Un
temporitzador és una unitat de systemd: editeu-lo a `Utilitats > Connectors > Serveis` (`F4`).
