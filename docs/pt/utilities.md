# Utilitários

## Editar o ambiente

*Utilitários > Editar ambiente* mostra as variáveis de ambiente que os programas iniciados pelo Navigator recebem,
e permite alterá-las.

![O Editor de variáveis de ambiente: as variáveis numa lista e o valor daquela sob o cursor](shots/environment.svg)

- *Variáveis* lista os nomes. O valor daquela sob o cursor fica na linha *Valor*, onde você pode editá-lo.
- *Renomear* dá outro nome à variável.
- *Anexar* acrescenta uma variável nova.
- *Excluir* remove a variável sob o cursor.
- *OK* mantém as alterações; *Cancelar* descarta todas.

As alterações chegam aos programas que o Navigator inicia dali em diante: o visualizador e o editor externos, os
comandos do menu do usuário e o shell no console. Elas duram até você sair do Navigator.

## Informações do sistema

*Utilitários > Informações do sistema* mostra o que é a máquina: a *Placa-mãe* e o processador, as *Unidades de
disco*, a *Memória*, e em *Outros* o sistema, o kernel, o nome do host e há quanto tempo ela está ligada.

![A caixa Informações do sistema: a placa-mãe, os discos, a memória e o sistema](shots/system-information.svg)

## Calendário

*Utilitários > Calendário* mostra um mês, com o dia de hoje marcado. Abaixo das semanas, o dia sob o cursor é
escrito por extenso no formato de data das configurações de [País](settings.md#país).

![A janela Calendário mostrando janeiro de 2026](shots/calendar.svg)

| Tecla | O que faz |
|---|---|
| Setas | Movem de dia em dia |
| `PgUp`, `PgDn` | O mês anterior e o seguinte |
| `Ctrl+PgUp`, `Ctrl+PgDn` | O ano anterior e o seguinte |
| `M`, `Y` | Escolhem um mês, ou um ano, numa lista |
| `T` | Vai para hoje; também o botão *Ir para hoje* |
| `C` | Alterna entre o outro calendário e o gregoriano |
| `Esc` | Fecha o calendário |

O menu *Calendário* tem os mesmos comandos e mais dois. *Sistema de calendário* mostra o mês em outro calendário,
como o hebraico, o islâmico ou o persa. *Exibir calendário* diz o que dele aparece ao lado do mês gregoriano: só o
mês dele, o dia escrito por extenso nele abaixo do mês gregoriano, o mês dele com o dia gregoriano escrito por
extenso abaixo, ou os dois meses lado a lado.

## Tabela de caracteres

`Ctrl+B`, ou *Utilitários > Tabela de caracteres*, encontra um caractere e o digita onde está o cursor.

![A caixa Tabela de caracteres: os blocos à esquerda, os caracteres do Basic Latin, e o nome e os códigos do escolhido](shots/character-table.svg)

- *Buscar* encontra caracteres pelo nome, como `arrow` ou `euro`.
- A lista à esquerda escolhe um grupo de caracteres, e a linha abaixo dela filtra os grupos pelo nome.
- A grade à direita mostra o grupo. O caractere sob o cursor é descrito embaixo.
- *Inserir* digita o caractere, e *Copiar* o põe na área de transferência.

Num terminal configurado para caracteres ASCII simples, a tabela é a *Tabela ASCII* do DOS Navigator: 256
caracteres, com o código daquele sob o cursor em decimal e em hexadecimal.

## SmartPad

`Alt+Q`, ou *SmartPad* no menu `≡`, abre um bloco de notas que é guardado de uma sessão para a outra. Cada vez que
ele abre, acrescenta no fim uma linha com a data e a hora e põe o cursor abaixo dela, de modo que o bloco se lê
como um diário. Ele é uma janela do [editor](editor.md), e se salva sozinho quando você o fecha.

## O menu do sistema

O menu `≡`, na ponta esquerda da barra de menus, tem o que diz respeito ao Navigator como um todo.

| Item | O que faz |
|---|---|
| *Sobre* | Mostra a versão, a licença e o autor |
| *Paleta de comandos* | Encontra qualquer [comando](windows.md#paleta-de-comandos) por algumas das suas letras |
| *Redesenhar tela* | Pinta a tela inteira de novo, por cima do que outro programa deixou nela |
| *Descanso de tela* | Inicia a proteção de tela agora |
| *Captura de tela*, `Shift+Alt+Ins` | Copia um retângulo da tela para a área de transferência |
| *Tela do usuário*, `Alt+F5` | Mostra o [console](console.md#o-console) até que uma tecla seja pressionada |
| *Janela de saída*, `Ctrl+O` | Guarda as janelas para digitar no console, e as traz de volta |
| *SmartPad*, `Alt+Q` | Abre o [bloco de notas](#smartpad) |
| *Lixeira lig/desl* | Mostra ou esconde a lixeira sobre a qual os arquivos são soltos para serem excluídos |
| *Jogo*, `Alt+F9` | Abre [o jogo](game.md) |

`Alt+X` sai do Navigator. Ele pergunta antes; *Não perguntar mais* na pergunta, ou *Sair do programa* na página
[Confirmações](settings.md#confirmações), desliga a pergunta.
