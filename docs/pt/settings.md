# Configurações

*Opções > Configurações* reúne todas as configurações em quinze páginas. `Ctrl+PgUp` e `Ctrl+PgDn` mudam de página;
os itens de *Opções > Configuração* e *Opções > Gerenciador de arquivos* abrem a caixa na sua própria página.
Deixar o mouse parado sobre uma opção mostra o que ela faz.

*OK* aplica as alterações na hora e as grava em `navigator.ini`. *Cancelar* as descarta.

![A caixa Configurações na página Confirmações, com as abas das páginas no topo](shots/settings.svg)

## Sistema

![A caixa Configurações na página Sistema: as opções, o diretório temporário, o que fazer numa falha inesperada, o relatório de paradas e o acesso root](shots/settings-system.svg)

- *Editor interno* e *Visualizador interno*: `F4` e `F3` usam o editor e o visualizador do próprio Navigator.
  Desligadas, executam o programa indicado em `$EDITOR` e `$PAGER`.
- *Área de transf. do sistema*: copiar para a área de transferência do desktop e colar dela. Desligada, o
  Navigator mantém uma área de transferência própria.
- *Mostrar arquivos ocultos*: um painel novo mostra os arquivos ocultos. `Ctrl+H` alterna um painel.
- *Sync após copiar*: cada arquivo copiado é gravado de fato no disco antes de contar como concluído.
- *Usar terminal interno*: `Ctrl+O` mostra o console dentro do Navigator. Desligada, entrega o terminal inteiro
  ao shell.
- *Janelas de comando ampliadas* e *Janelas de comando modais*: como abre um comando executado numa janela
  própria.
- *Diretório temporário*: onde ficam os arquivos temporários. Vazio significa `$TMPDIR`.
- *Falhas inesperadas*: um erro inesperado mostra uma mensagem com os detalhes, ou fecha o Navigator e os
  imprime.
- *Relatar parada após*: quantos segundos o Navigator pode deixar de responder antes que o motivo seja gravado em
  `errors.log`.
- *Acesso root*: como uma etapa que teve a permissão recusada pode ser refeita como root: por `sudo`, por
  `pkexec`, ou nunca.
- *Root aberto quando ocioso*: por quantos minutos o acesso root fica aberto depois do último uso. Veja
  [Trabalhar como root](as-root.md).

## Inicialização

![A caixa Configurações na página Inicialização: as opções de início e de encerramento](shots/settings-startup.svg)

- *Executar menu do usuário*: o menu do usuário (`F2`) abre quando o Navigator inicia.
- *Limpar histórico*: as entradas de histórico que não estão fixadas são removidas a cada início.
- *Sair após 1 hora inativo*: o Navigator fecha depois de uma hora sem nenhuma tecla ou clique.
- *Salvar desktop automaticamente*: as janelas são salvas quando você sai e restauradas no próximo início.
- *Preservar diretório*: o painel ativo mantém seu diretório depois de um comando, e numa área de trabalho
  restaurada.

## Interface

![A caixa Configurações na página Interface: as opções da tela, o tamanho do histórico e o atraso das dicas, e o idioma, as cores, os glifos, os sinais, a direção, as abas e a faixa de janelas](shots/settings-interface.svg)

- *Relógio*, *Ocultar barra de menu*, *Ocultar linha de status*: o relógio na barra de menus, a própria barra de
  menus até `F10`, e a barra de teclas na última linha.
- *ESC p/ tela do usuário*: `Esc` numa linha de comando vazia mostra o console até a próxima tecla.
- *Ocultar linha de comando* e *Auto-ocultar linha de comando*: ocultam a linha de comando sempre, ou enquanto
  ela está vazia.
- *Cursor em bloco no Insert*: um cursor em bloco na linha de comando.
- *Guardar posição do editor* e *Guardar posição do visualizador*: um arquivo reabre na janela, e no ponto, em
  que foi deixado.
- *Histórico do editor*, *Histórico do visualizador*, *Histórico de diretórios*: mantêm as listas que `Alt+PgUp`,
  `Alt+PgDn` e `Alt+Backspace` mostram.
- *Tam. histórico*: quantas entradas cada lista de histórico guarda.
- *Atraso da dica (ms)*: quanto tempo o mouse fica parado antes de aparecer uma dica; 0 para nenhuma.
- *Idioma*: o idioma dos rótulos e das mensagens.
- *Cores*: quantas cores enviar ao terminal.
- *Glifos*: quais caracteres se supõe que a fonte do terminal tenha: ASCII simples, Unicode, ou os ícones de uma
  Nerd Font.
- *Esmaecer sob diálogos*: o que está atrás de um diálogo é pintado esmaecido.
- *Sinais*: como as caixas de seleção e os botões de opção são desenhados.
- *Dir. do texto*: da esquerda para a direita, da direita para a esquerda, ou conforme o idioma se lê.
- *Abas (config.)*: onde esta caixa mostra suas abas.
- *Menu: janelas*: se as janelas abertas aparecem na barra de menus, por número ou com seus títulos.

## Confirmações

Cada caixa faz o Navigator perguntar antes da ação: excluir um arquivo, excluir vários, excluir um diretório que
não está vazio, excluir arquivos somente leitura, criar um diretório que uma cópia indica, um arrastar e soltar,
sair, salvar no editor, excluir um favorito, e fechar uma janela de comando cujo comando ainda está em execução.

## Proteção

![A caixa Configurações na página Proteção: as proteções de tela selecionadas e as disponíveis, e o tempo até uma começar](shots/settings-savers.svg)

Uma proteção de tela toma conta da tela depois de um tempo sem nenhuma tecla ou clique.

- As proteções em *Selecionados* se revezam. *Adicionar* traz uma de *Disponíveis*, e *Remover* a retira.
- *Hora* é quanto tempo esperar, ou *Nunca*.
- *Mouse chama a proteção*: levar o ponteiro ao canto superior direito inicia uma proteção na hora; enquanto ele
  está no canto inferior direito, nenhuma inicia.

## País

![A caixa Configurações na página País: o formato de data, a hora, o primeiro dia da semana, o calendário e um exemplo](shots/settings-country.svg)

- *Form. de data*: a ordem em que as datas são escritas, ou *Personalizado* com o formato escrito na linha
  *Formato próprio*.
- *Hora*: relógio de 12 ou de 24 horas.
- *Semana começa*: o primeiro dia da semana nos calendários.
- *Sistema do calend.* e *Exibir calendário*: qual calendário a janela Calendário mostra, e se ele fica ao lado do
  gregoriano.

*Exemplo* mostra uma data e uma hora escritas como foi escolhido.

## Editor/Visualizador

![A caixa Configurações na página Editor/Visualizador: as opções do editor, as do visualizador, as margens, o tamanho da tabulação, o fim de linha e a codificação alternativa](shots/settings-editor-viewer.svg)

Com o que uma nova janela de editor ou de visualizador começa. A maioria das opções do editor pode ser alternada
para uma janela pelo seu menu *Opções*.

Opções do editor:

- *Criar backups*: salvar com `F2` guarda o arquivo antigo como `NAME.bak`.
- *Backspace desfaz recuo*: `Backspace` nos espaços iniciais volta ao recuo de uma linha acima.
- *Autofechar parênteses*: digitar `(`, `{` ou `[` também digita o seu par.
- *Recuo automático*: `Enter` recua a nova linha como a de cima.
- *Quebra automática* e *Justificar ao quebrar*: uma linha digitada além da margem direita é quebrada, e a linha
  que fica para trás é alargada até a margem.
- *Blocos verticais*: os blocos são marcados como colunas.
- *Preenchimento ótimo*: espaços que chegam a uma parada de tabulação são gravados como uma tabulação.
- *Realçar linha* e *Realçar coluna*: a linha e a coluna do cursor são realçadas.
- *Blocos persistentes*: o bloco continua marcado quando o cursor se move. *Sobrescrever blocos*, com essa
  desligada: digitar e colar substituem o bloco.
- *Travar arquivo*: o editor mantém no seu arquivo uma trava que outros programas podem ver.
- *Tecla Tab insere tabs*: `Tab` insere um caractere de tabulação, não espaços.
- *Números de linha*: as linhas são numeradas à esquerda.
- *Servidor de linguagem*: um novo editor abre seu texto no [servidor de linguagem](editor.md#servidores-de-linguagem)
  que `lsp.ini` indica para ele. Desligada por padrão, pois inicia um programa.
- *Faixa de opções*: a moldura inferior mostra as opções da janela, e um clique alterna uma delas.

Opções do visualizador: *Modo hex* abre os arquivos em hexadecimal, *Quebrar linhas* quebra as linhas longas, e
*Faixa de opções* é como a do editor.

- *Margem esquerda*, *Margem direita*, *Parágrafo*: as margens para a
  [formatação de parágrafos](editor.md#margens).
- *Tamanho da tab*: a largura de uma tabulação.
- *Fim de linha (editor)*: o fim de linha que um arquivo novo recebe.
- *Codificação não UTF-8*: como o editor lê um arquivo que não está em UTF-8.

## Tipos de visualização

![A caixa Configurações na página Tipos de visualização: cada tipo de arquivo que o F3 mostra de forma especial, com uma caixa para ativá-lo e suas máscaras de arquivo](shots/settings-viewer-types.svg)

Quais arquivos o `F3` mostra como algo diferente do seu texto: Markdown, reStructuredText e HTML como uma página,
PDF como o seu texto, imagens como imagens, CSV e TSV como uma tabela, e arquivos estruturados (JSON, YAML, TOML,
XML) como uma árvore. Cada um tem uma caixa para ativá-lo e uma linha de
[máscaras de arquivo](panels.md#máscaras-de-arquivo) que diz a quais arquivos se aplica. *Bancos SQLite* é a máscara dos
arquivos a abrir como banco de dados.

## Painéis de arquivos

![A caixa Configurações na página Painéis de arquivos: o comportamento e as opções de exibição dos painéis, o botão direito, e a memória das configurações de diretórios](shots/settings-file-manager.svg)

Operação:

- *Acompanhar a árvore*: o painel segue o cursor na árvore ao lado.
- *Arrastar-e-soltar das colunas*: os arquivos podem ser arrastados para fora de um painel com o mouse.
- *Bipe após copiar*: o sinal sonoro do terminal toca quando uma cópia termina.
- *ENTER abre compactado*: `Enter` num arquivo compactado entra nele como num diretório.
- *ENTER monta imagens de disco*: `Enter` num arquivo `.iso` ou `.img` o monta e o abre.
- *SPACE alterna seleção*, *DEL exclui arquivo(s)*, *BS - ir ao diretório superior*: essas teclas agem no painel
  enquanto a linha de comando está vazia.
- *Usar teclas ←/→*: as setas, `Home` e `End` editam uma linha de comando que tem texto. Desligada, fazem isso com
  `Shift`.
- *Auto-atualizar painéis*: um painel relê seu diretório quando ele muda no disco.
- *F8 move para a Lixeira*: `F8` move os arquivos para a Lixeira em vez de excluí-los.
- *Passar outros ao desktop*: `Enter` num arquivo sem programa definido para ele o abre no aplicativo do desktop.
- *Cursor na última posição*: ao voltar a um diretório, o cursor fica onde foi deixado.
- *Largura da coluna Miller*: a largura de uma coluna na exibição Miller.

Exibição:

- *Títulos de colunas*: uma linha de cabeçalho sobre as colunas.
- *Divisória de info*: uma linha sobre os totais abaixo da listagem.
- *Sinal de marca* e *Símbolo*: um arquivo marcado é indicado por um sinal, e qual sinal.
- *Linha do destino do link*: uma linha abaixo do painel mostra para onde aponta um link simbólico.
- *Sinalizadores de opção*: a moldura inferior mostra as opções do painel, e um clique alterna uma delas.
- *Status do Git*: numa árvore de trabalho do git, o status de cada arquivo, e o branch no título.

*Botão direito* escolhe o que o botão direito do mouse faz num painel: abrir o menu de contexto, ou marcar
arquivos. *Lembrar configurações de diretórios* escolhe quais diretórios guardam sua própria ordenação, exibição,
colunas e máscara de arquivos.

## Painel de info

![A caixa Configurações na página Painel de info: as linhas que o painel de informações mostra, todas marcadas](shots/settings-drive-info.svg)

Quais linhas o painel de informações (`Ctrl+L`) mostra: o nome do diretório, seus totais, o arquivo sob o cursor,
os detalhes de mídia, o tamanho do volume, o espaço livre e o rótulo, a memória da máquina, e o arquivo de
informações do diretório.

## Padrões do painel

![A caixa Configurações na página Padrões do painel: a ordenação, as linhas abaixo da listagem, o painel esquerdo e o modo do painel](shots/settings-panel-defaults.svg)

Como começam os painéis de um novo gerenciador de arquivos.

- *Ordenar por* e *Ordem inversa*: a ordem em que os arquivos são listados.
- *Tamanho de diretórios*: o tamanho de cada diretório é calculado e mostrado.
- *Arquivo atual*, *Arquivos selecionados*, *Totais*, *Espaço livre*: as linhas abaixo da listagem.
- *Realce de arquivos*: os arquivos são coloridos conforme o tipo.
- *Executáveis primeiro* e *Compactados primeiro*: esses arquivos são listados antes dos outros.
- *Painel esquerdo no novo Gerenciador*: um painel de arquivos, o painel de informações, uma árvore, ou nada.
- *Exibição*: a exibição simples, detalhada ou em lista.

## Colunas

![A caixa Configurações na página Colunas: as colunas para o disco, para uma busca de arquivos e para um arquivo compactado](shots/settings-column-defaults.svg)

Quais colunas um painel mostra na exibição detalhada, definidas separadamente para três tipos de listagem. `Alt+K`
as muda para um painel; veja [Configurar colunas](panels.md#configurar-colunas).

- *Disco*: um diretório no disco ou num servidor. As colunas são *Tamanho*, *Atributos*, *Links* (quantos nomes o
  arquivo tem), *Proprietário* e *Data*.
- *Busca*: a listagem com que [Localizar arquivo](panels.md#localizar-arquivo) preenche um painel. As mesmas colunas.
- *Compact.*: dentro de um arquivo compactado. *Tam. original*, *Tam. compactado*, *Taxa* (quanto foi
  compactado), *Atributos*, *Proprietário* e *Data*.

## Realce

![A caixa Configurações na página Realce: as máscaras de arquivo dos cinco grupos que os painéis colorem](shots/settings-highlight-groups.svg)

As [máscaras de arquivo](panels.md#máscaras-de-arquivo) dos cinco grupos que os painéis colorem: *Imagens*, *Áudio e
vídeo*, *Documentos*, *Código-fonte* e *Temporários*. Um arquivo que corresponde à máscara de um grupo é listado
na cor desse grupo enquanto *Realce de arquivos* estiver marcado para o painel. As cores em si são as do tema,
alteradas em *Opções > Cores* ([Cores](customizing.md#cores)).

Esses grupos colorem os nomes nos painéis; as cores que o texto dentro de um arquivo recebe no visualizador e no
editor são definidas em `highlight.ini` ([Realce de sintaxe](editor.md#realce-de-sintaxe)).

## Comunicações

![A caixa Configurações na página Comunicações: os tempos das conexões, os arquivos baixados, a integração com o desktop, as opções do ssh e as notificações](shots/settings-remote.svg)

- *Manter conexão a cada*: com que frequência uma mensagem é enviada para manter aberta uma conexão com um
  servidor.
- *Espera ao conectar*: quanto tempo esperar que um servidor responda.
- *Fechar conexão ociosa após*: quanto tempo uma conexão sem uso fica aberta.
- *Procurar alterações a cada*: com que frequência o diretório de um servidor é verificado em busca de
  alterações.
- *Arquivo baixado e alterado por um programa volta*: se esse arquivo é enviado de volta: depois de perguntar,
  sempre, ou nunca.
- *Integração com o desktop*: quais serviços do desktop são usados para volumes, links e para abrir arquivos.
- *Opções do ssh no shell remoto*: palavras acrescentadas ao comando `ssh` de todo shell remoto.
- *Notificar quando uma operação longa termina sem ninguém ver*: como o desktop é avisado de que uma operação
  longa terminou enquanto o terminal estava em segundo plano.

## Ferramentas

![A caixa Configurações na página Ferramentas: os arquivos de identidade do age, e com que frequência a lista de processos, os serviços e o monitor do sistema leem](shots/settings-tools.svg)

- *Arquivos de identidade do age*: os arquivos de chave com que o `age` descriptografa.
- *Lista de processos lê a cada*, *Serviços leem a cada*, *Monitor do sistema lê a cada*: com que frequência
  essas janelas se atualizam.
- *Gerenciador de serviços*: com qual gerenciador de serviços a janela Serviços conversa.
- *Linhas de journal no F3*: quanto do log de um serviço o `F3` mostra ao abrir.
