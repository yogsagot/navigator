# Còpies de seguretat

El connector backups obre dipòsits de [restic](https://restic.net) i de [BorgBackup](https://www.borgbackup.org) en
un plafó. Les instantànies d'un dipòsit es mostren com a directoris, i dins de cadascuna hi ha el que va desar. `F3`
mostra un fitxer tal com era aleshores, i `F5` en copia fitxers i directoris cap a l'altre plafó: podeu restaurar només
el que necessiteu sense restaurar tota la instantània. Des d'aquí no es pot canviar res d'un dipòsit.

El connector executa ell mateix `restic` o `borg`, de manera que el que feu servir ha d'estar instal·lat. Si falta
l'ordre, la seva entrada de menú queda en gris i diu què cal instal·lar.

## Obrir un dipòsit

- `Utilitats > Enllaç > Dipòsit restic...` o `Dipòsit borg...`, o les mateixes entrades sota *Enllaç* a la llista
  d'`Alt+F1`/`Alt+F2`. Escriviu el dipòsit tal com el donaríeu a l'eina: un directori com `/srv/backup`, o un de
  remot com `sftp:ann@nas:/srv/restic`, `s3:s3.amazonaws.com/bucket` o `ssh://ann@nas/./borg`.
- Sobre el directori d'un dipòsit en un plafó, *Connectors > Obre com a dipòsit de còpies* del menú contextual.

`Alt+H` (Desconnecta) el tanca, com fa amb qualsevol enllaç.

## Què es mostra

| On | Què |
|---|---|
| L'arrel | restic: cada instantània, amb el nom de quan es va fer i el seu id curt (`2026-12-08_101500_ab12cd34`). borg: cada arxiu amb el seu propi nom |
| Dins d'una instantània | Els fitxers i directoris que va desar, amb les seves mides, dates i permisos; els enllaços mostren on apuntaven |

restic llista un directori cada vegada, així que fins i tot una instantània enorme s'obre de pressa. borg només pot
llistar un arxiu sencer, de manera que el primer pas dins d'un arxiu de borg en llegeix tots els noms de fitxer (un sol
cop: la llista es conserva). Un arxiu gran pot trigar una estona.

`F3` obté primer el fitxer sencer, perquè cap de les dues eines no pot llegir només una part d'un fitxer.

## Contrasenyes

Quan el dipòsit està xifrat, Navigator en demana la contrasenya (borg en diu frase de pas), i *Desa a l'anell de
claus* la guarda a l'anell de claus de l'escriptori. Arriba a l'eina a través del seu entorn (`RESTIC_PASSWORD`,
`BORG_PASSPHRASE`), mai en una línia d'ordres que altres programes podrien veure.

Si el vostre entorn ja dona la contrasenya a l'eina (`RESTIC_PASSWORD_FILE`, `RESTIC_PASSWORD_COMMAND`,
`BORG_PASSCOMMAND` i similars), no es demana res.

El connector llegeix els dipòsits de restic sense bloquejar-los (`--no-lock`), així que pot navegar-hi mentre s'està
fent una còpia de seguretat. Per a borg, es fa servir la línia d'ordres de la 1.x.
