# Lista de processos

*Utilitários > Plugins > Lista de processos* mostra os processos em execução.

![A janela Lista de processos: oito processos com o usuário, o estado, a parcela de CPU, a memória e o comando](shots/process-list.svg)

| Tecla | O que faz |
|---|---|
| Digitar, `F4` | Filtra a lista para os processos cujo comando, nome, usuário ou número contém o texto; `Esc` limpa o filtro |
| `Ctrl+T` | Mostra os processos como uma árvore de pais e filhos |
| `Ctrl+H` | Mostra apenas os seus próprios processos |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Ordenam por número, usuário, estado, carga de CPU, memória, comando |
| `Left`, `Right` | Rolam os comandos longos |
| `F3` | Mostra os detalhes de um processo |
| `F7` | Envia um sinal à sua escolha |
| `F8`, `Del` | Encerram o processo, depois de perguntar |
| `Ctrl+R` | Lê a lista de novo |

Um clique no título de uma coluna ordena por ela. Quando um sinal é recusado por falta de permissão, é oferecido
enviá-lo como root.

## Monitor do sistema

*Utilitários > Plugins > Monitor do sistema* mostra a carga de cada processador, a memória e o swap em uso, e as temperaturas
e as velocidades dos ventiladores que a máquina informa.

![A janela Monitor do sistema: uma barra para cada processador, a memória e o swap, e duas temperaturas](shots/system-monitor.svg)
