# Cron

O complemento cron mostra nunha soa xanela todo o que se executa segundo unha programación neste ordenador: a súa propia crontab, as crontabs do sistema (`/etc/crontab` e `/etc/cron.d`) e os temporizadores de systemd, os do sistema e os seus.

## A xanela

`Utilidades > Complementos > Tarefas cron e temporizadores...` ábrea. Cada fila é unha tarefa ou un temporizador, primeiro o que se executa antes:

| Columna | Que mostra |
|---|---|
| *Seguinte* | Cando se executa a próxima vez, calculado a partir da programación (para un temporizador, segundo di systemd); `@reboot` para unha tarefa que se executa no arranque |
| *Programación* | A programación de cron (`*/15 * * * *`, `@daily`), ou *temporizador* |
| *Usuario* | Como quen se executa |
| *Orixe* | `crontab` para as súas, o nome do ficheiro do sistema, ou a unidade do temporizador (*(seu)* para as súas propias) |
| *Orde* | O que se executa, ou o servizo que inicia un temporizador |

A axuda emerxente dunha fila di cando se executou un temporizador por última vez, e en que liña de que ficheiro está unha tarefa. Unha tarefa que xa non se volverá executar segundo a súa programación aparece atenuada. `Ctrl+R` volve lelo todo.

## Teclas

| Tecla | Que fai |
|---|---|
| `F4`, `Enter` | *Editar*: a súa crontab, ou o ficheiro do sistema no que está a tarefa, no editor de Navigator |
| `Ins` | *Novo*: a súa crontab no editor, cunha liña que explica como se escribe unha tarefa |
| `F3` | *Rexistro*: o diario do servizo dun temporizador, seguido no visor (cron escribe a saída das súas tarefas no rexistro do sistema, ou envíaa por correo) |
| `F5` | *Executar agora*: o servizo dun temporizador iníciase agora; a orde dunha tarefa cron ponse na liña de ordes para que a lea e a execute |

## Editar a súa crontab

`F4` sobre unha das súas tarefas (ou `Ins`) abre a súa crontab no editor. Ao gardala (`F2`), instálase con `crontab` e a xanela vólvea ler. Se cron a rexeita -- un erro nunha programación --, móstrase o que dixo cron e non cambia nada: corrixa a liña e garde de novo.

As crontabs do sistema ábrense tal como están; gardalas precisa root, que o editor ofrece (*Como root*). Un temporizador é unha unidade de systemd: edíteo en `Utilidades > Complementos > Servizos` (`F4`).
