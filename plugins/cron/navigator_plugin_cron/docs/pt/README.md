# Cron

O plugin cron mostra numa só janela tudo o que é executado de forma agendada neste computador: o seu próprio crontab,
os crontabs do sistema (`/etc/crontab` e `/etc/cron.d`) e os timers do systemd, os do sistema e os seus.

## A janela

`Utilitários > Plugins > Tarefas cron e temporizadores...` a abre. Cada linha é uma tarefa ou um temporizador, com o que
vai ser executado primeiro no topo:

| Coluna | O que mostra |
|---|---|
| *Próxima* | Quando vai ser executado da próxima vez, calculado a partir da agenda (para um temporizador, como o systemd informa); `@reboot` para uma tarefa executada na inicialização |
| *Agenda* | A agenda do cron (`*/15 * * * *`, `@daily`), ou *temporizador* |
| *Usuário* | Como quem é executado |
| *Origem* | `crontab` para os seus, o nome do arquivo do sistema, ou a unidade do temporizador (*(seu)* para os seus próprios) |
| *Comando* | O que é executado, ou o serviço que um temporizador inicia |

A dica de uma linha diz quando um temporizador foi executado pela última vez, e em que linha de qual arquivo está uma
tarefa. Uma tarefa que não vai mais ser executada pela sua agenda aparece esmaecida. `Ctrl+R` lê tudo de novo.

## Teclas

| Tecla | O que faz |
|---|---|
| `F4`, `Enter` | *Editar*: o seu crontab, ou o arquivo do sistema em que a tarefa está, no editor do Navigator |
| `Ins` | *Novo*: o seu crontab no editor, com uma linha que explica como se escreve uma tarefa |
| `F3` | *Log*: o diário do serviço de um temporizador, acompanhado no visualizador (o cron grava a saída das suas tarefas no log do sistema, ou a envia por e-mail) |
| `F5` | *Executar agora*: o serviço de um temporizador é iniciado agora; o comando de uma tarefa cron é colocado na linha de comando para você ler e executar |

## Editar o seu crontab

`F4` numa das suas tarefas (ou `Ins`) abre o seu crontab no editor. Quando você o salva (`F2`), ele é instalado com
`crontab`, e a janela o lê de novo. Se o cron o recusar -- um erro numa agenda --, o que o cron disse é mostrado e nada
muda: corrija a linha e salve de novo.

Os crontabs do sistema abrem como estão; salvá-los exige root, o que o editor oferece (*Como root*). Um temporizador é
uma unidade do systemd: edite-o em `Utilitários > Plugins > Serviços` (`F4`).
