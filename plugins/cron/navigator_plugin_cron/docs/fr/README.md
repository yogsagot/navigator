# Cron

Le plugin cron montre dans une seule fenêtre tout ce qui s'exécute selon une planification sur cet ordinateur : votre
propre crontab, les crontabs du système (`/etc/crontab` et `/etc/cron.d`) et les minuteries de systemd, celles du
système et les vôtres.

## La fenêtre

`Utilitaires > Plugins > Tâches cron et minuteries...` l'ouvre. Chaque ligne est une tâche ou une minuterie, la
prochaine à s'exécuter en premier :

| Colonne | Ce qu'elle montre |
|---|---|
| *Prochaine* | Quand elle s'exécute la prochaine fois, calculé à partir de la planification (pour une minuterie, selon systemd) ; `@reboot` pour une tâche qui s'exécute au démarrage |
| *Planification* | La planification cron (`*/15 * * * *`, `@daily`), ou *minuterie* |
| *Util.* | Sous quel utilisateur elle s'exécute |
| *Source* | `crontab` pour les vôtres, le nom du fichier du système, ou l'unité de la minuterie (*(la vôtre)* pour les vôtres) |
| *Commande* | Ce qui s'exécute, ou le service qu'une minuterie démarre |

L'infobulle d'une ligne indique quand une minuterie s'est exécutée pour la dernière fois, et sur quelle ligne de quel
fichier se trouve une tâche. Une tâche qui ne s'exécutera plus selon sa planification est grisée. `Ctrl+R` relit tout.

## Touches

| Touche | Effet |
|---|---|
| `F4`, `Enter` | *Modifier* : votre crontab, ou le fichier du système où se trouve la tâche, dans l'éditeur de Navigator |
| `Ins` | *Nouveau* : votre crontab dans l'éditeur, avec une ligne qui explique comment s'écrit une tâche |
| `F3` | *Journal* : le journal du service d'une minuterie, suivi dans la visionneuse (cron écrit la sortie de ses tâches dans le journal du système, ou l'envoie par courrier) |
| `F5` | *Exécuter maintenant* : le service d'une minuterie démarré tout de suite ; la commande d'une tâche cron placée sur la ligne de commande pour que vous la lisiez et l'exécutiez |

## Modifier votre crontab

`F4` sur l'une de vos tâches (ou `Ins`) ouvre votre crontab dans l'éditeur. Quand vous l'enregistrez (`F2`), elle est
installée avec `crontab`, et la fenêtre la relit. Si cron la refuse -- une erreur dans une planification --, ce que
cron a dit s'affiche et rien ne change : corrigez la ligne et enregistrez à nouveau.

Les crontabs du système s'ouvrent telles quelles ; les enregistrer exige root, ce que l'éditeur propose (*Comme root*).
Une minuterie est une unité systemd : modifiez-la dans `Utilitaires > Plugins > Services` (`F4`).
