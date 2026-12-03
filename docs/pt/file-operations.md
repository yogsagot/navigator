# Operações com arquivos

Copiar, mover, criar links, dividir e codificar atuam sobre a seleção: os arquivos marcados do painel ativo ou, quando
nada está marcado, o arquivo sob o cursor. A maioria dessas operações propõe o diretório do outro painel como lugar
para o resultado.

## Copiar e mover

`F5` copia a seleção e `F6` a renomeia ou move. Ambos abrem a mesma caixa: uma linha que diz para onde, os modos de
cópia e quatro opções.

![A caixa Copiar: para onde copiar, o que fazer com os arquivos que já estão lá e quatro opções](shots/copy.svg)

### Para onde

O que você digita na linha decide o que acontece:

| Você digita | O que significa |
|---|---|
| Um diretório que existe, ou um nome terminado em `/` | Os arquivos vão para esse diretório |
| Um nome com `*` ou `?` | Cada arquivo é renomeado por essa máscara no destino |
| Qualquer outro nome, com um arquivo selecionado | O novo nome do arquivo |
| Qualquer outro nome, com vários arquivos selecionados | Um diretório a criar e para onde copiar |

A máscara é aplicada separadamente ao nome e à extensão: `*.bak` dá a todos os arquivos a extensão `bak`. Uma máscara
sem ponto cobre o nome inteiro, de modo que `*` mantém cada nome como está.

`F10`, ou o botão *Árvore*, escolhe o diretório numa árvore. `Down` na linha abre o histórico dos lugares para onde
você copiou antes.

### O que fazer com os arquivos que já estão lá

| Modo | O que faz |
|---|---|
| *Sobrescrever todos os existentes* | Substitui-os sem perguntar |
| *Anexar a todos os existentes* | Acrescenta cada arquivo ao final do que já está lá |
| *Perguntar antes de sobrescrever* | Pergunta para cada um. A resposta pode valer para todos os restantes |
| *Ignorar todos os existentes* | Deixa-os como estão e copia os outros |
| *Atualizar arquivos antigos* | Substitui um arquivo só quando o que está sendo copiado é mais novo |

Quando ele pergunta, *Renomear* permite dar outro nome à cópia.

### Opções

- *Verificar espaço livre* para antes de copiar quando o destino não tem espaço suficiente.
- *Preservar atributos* mantém permissões, dono e datas nas cópias. O que não pôde ser mantido é informado; a cópia
  em si é concluída mesmo assim.
- *Seguir links simbólicos* copia aquilo para que o link aponta, e não o próprio link.
- *Remover originais* exclui os originais depois de copiados, o que transforma a cópia em movimentação.

O modo e as opções são lembrados até você sair do Navigator.

### Durante a execução

A caixa de progresso mostra a velocidade e o tempo restante. *Segundo plano* manda a cópia para segundo plano para
que você continue trabalhando: uma porcentagem aparece na barra de menus, e um clique nela traz a caixa de volta. Se
a cópia tiver uma pergunta enquanto estiver em segundo plano, a porcentagem mostra um `?` e espera por você. *Parar*
pergunta antes de abandonar a cópia.

Os arquivos que foram copiados perdem a marcação; os que foram ignorados a mantêm.

`Ctrl+Z` desfaz a cópia; veja [Desfazer](#desfazer).

## Criar um diretório

`F7` cria um diretório no painel ativo. Digite um caminho como `a/b/c` para criar todos os diretórios no caminho, ou
vários nomes separados por `;` para criar vários.

![A caixa Criar diretório, com uma linha para o nome](shots/make-directory.svg)

## Renomeação rápida

`Shift+F6`, ou *Arquivo > Ferramentas de renomeação > Renomeação rápida*, pede numa pequena caixa o novo nome do
arquivo sob o cursor. Ela renomeia um arquivo no lugar onde está; para mover um arquivo, ou para renomear vários por
uma máscara, use `F6`.

## Renomeação múltipla

`Alt+A`, ou *Arquivo > Ferramentas de renomeação > Renomeação múltipla*, renomeia os arquivos marcados por um único
padrão. A lista na metade inferior mostra cada novo nome antes de qualquer coisa ser feita, e a linha abaixo dela diz
o que está errado quando um nome não pode ser usado: um nome vazio, um nome com `/`, dois arquivos com o mesmo nome,
ou um nome que já está em uso.

![A caixa Renomeação múltipla: as máscaras, buscar e substituir, as opções, o contador e a lista de nomes antigos e novos](shots/multi-rename.svg)

Um novo nome é formado em três etapas.

**As máscaras.** *Máscara de nome* forma o nome e *Máscara de extensão* a extensão. O texto é usado como está, e um
marcador entre colchetes é substituído:

| Marcador | Representa |
|---|---|
| `[N]` | O nome antigo sem a extensão |
| `[N3]` | O terceiro caractere dele |
| `[N2-5]` | Do segundo ao quinto caractere |
| `[N2-]` | Do segundo caractere em diante |
| `[N2,4]` | Quatro caracteres a partir do segundo |
| `[N-3-]` | Os três últimos caracteres |
| `[E]` | A extensão antiga, cortada das mesmas maneiras |
| `[P]` | O nome do diretório em que o arquivo está, cortado das mesmas maneiras |
| `[C]` | Um contador, a partir de *Contador*, *Passo* e *Dígitos* |
| `[C10+5:3]` | Um contador que começa em 10, avança de 5 em 5 e tem três dígitos: 010, 015, 020 |
| `[Y]` `[M]` `[D]` `[h]` `[m]` `[s]` | A data e a hora de modificação do arquivo |
| `[[]` `[]]` | Um `[` e um `]` |

Uma máscara de extensão vazia deixa o nome sem ponto.

**Buscar e substituir.** *Buscar* e *Substituir por* atuam sobre o nome inteiro formado pelas máscaras.

- *Expressão regular* trata a busca como uma expressão regular; a substituição pode então usar `\1` para um grupo.
- *Maiúsc./minúsc.* distingue letras maiúsculas de minúsculas.
- *Só a 1ª ocorrência* substitui uma ocorrência em cada nome, e não todas.

**Maiúsculas e minúsculas.** *Sem mudança*, *minúsculas*, *MAIÚSCULAS*, *Cada Palavra* ou *Só a primeira*.

*Limpar nomes* corrige os nomes antes das três etapas: bytes que não são UTF-8 são lidos na *Página de código* que
você escolher, caracteres de controle viram `_`, e nomes num mesmo diretório que diferem só por maiúsculas e
minúsculas são numerados.

Um arquivo cujo nome resulta igual é deixado como está. Nomes que se trocam entre os arquivos, `a` para `b` e `b` para
`a`, são renomeados corretamente.

### Nomes que precisam de limpeza

*Arquivo > Ferramentas de renomeação > Selecionar nomes inválidos* marca no painel todos os arquivos cujo nome
*Limpar nomes* alteraria: um nome que não é UTF-8 válido, um escrito numa forma Unicode decomposta, um com um
caractere de controle, e nomes que diferem de outro só por maiúsculas e minúsculas. `Alt+A` com *Limpar nomes*
marcado os renomeia em seguida.

## Excluir

`F8`, ou `Del` com a linha de comando vazia, exclui a seleção depois de perguntar. `Shift+F8`, `Shift+Del` ou
*Arquivo > Excluir um arquivo* exclui o arquivo sob o cursor, seja o que for que esteja marcado.

![A caixa Excluir perguntando se deve excluir um arquivo, com a opção Exclusão recursiva](shots/erase.svg)

- *Exclusão recursiva* exclui diretórios com tudo o que há neles, sem perguntar sobre cada um.
- *Mover para a Lixeira* aparece quando a [Lixeira](drives.md#a-lixeira) está em uso. Desmarcada, os arquivos são
  excluídos definitivamente.

Sem *Exclusão recursiva*, você é consultado sobre um diretório que não está vazio e sobre arquivos em que não pode
gravar; cada pergunta pode ser respondida para todos os restantes. Quais perguntas são feitas é definido na página
[Confirmações](settings.md#confirmações) das configurações.

Uma exclusão demorada pode ser mandada para segundo plano, assim como uma cópia.

## Desfazer

`Ctrl+Z`, ou *Arquivo > Desfazer operação*, desfaz a última operação com arquivos, e pressioná-lo de novo desfaz a
anterior, até cinquenta. Ele diz o que vai fazer e pergunta primeiro.

| Operação | O que Desfazer faz |
|---|---|
| Uma cópia, `F5` ou uma colagem | Remove o que a cópia criou, mas só os arquivos que não mudaram desde então: para a Lixeira no disco, definitivamente em outros lugares |
| Uma movimentação, `F6` ou recortar e colar | Move os arquivos de volta |
| Uma renomeação, `F6`, `Alt+F6`, `Shift+F6` ou `Alt+A` | Devolve os nomes antigos |
| Exclusão para a [Lixeira](drives.md#a-lixeira) | Restaura os arquivos da Lixeira |
| O novo diretório de `F7` | Remove-o, se ainda estiver vazio |

Um arquivo que uma cópia ou movimentação substituiu se perdeu definitivamente, e a pergunta diz quantos eram. A
exclusão definitiva, os atributos e os links não podem ser desfeitos, nem uma cópia ou movimentação para dentro ou
para fora de um arquivo compactado. A lista de operações dura até o Navigator ser encerrado e é compartilhada por
todas as janelas do gerenciador de arquivos. Enquanto a linha de comando tiver texto, `Ctrl+Z` fica para a linha de
comando.

## Atributos de arquivo

`Alt+E` altera os atributos da seleção. Só o que você altera é aplicado, de modo que arquivos que diferem em outros
aspectos mantêm suas diferenças. *Recursivo* aplica a alteração também a tudo o que há dentro dos diretórios.

![A caixa Atributos do arquivo na página Modo: os bits de permissão, o modo octal, o usuário, o grupo e a data](shots/file-attributes.svg)

- *Modo* tem as permissões: uma grade de leitura, gravação e execução para o dono, o grupo e os outros, o mesmo como
  número octal, o dono e o grupo, e a data e a hora. Na grade, `R`, `W` e `X` marcam uma linha inteira.
- *ACL* lista as entradas de controle de acesso além do modo, e as adiciona, edita e remove.
- *Xattrs* lista os atributos estendidos.
- *Sinalizadores* tem os sinalizadores do sistema de arquivos, como imutável e somente-anexar.

Um campo que mostra `?` significa que os arquivos diferem ali; deixe-o como está para manter cada arquivo como é.

### Entradas de ACL

*Adicionar* e *Editar* na página *ACL* abrem uma entrada. *Tipo* diz se ela nomeia um usuário ou um grupo, *Nome*
escolhe qual, e as *Permissões* são *Leitura*, *Gravação* e *Execução*. *Padrão, herdada por novos arquivos* faz dela
uma entrada padrão de um diretório: o que for criado dentro do diretório a herda.

### Atributos estendidos

*Adicionar* e *Editar* na página *Xattrs* abrem um atributo, seu *Nome* e seu *Valor*. Um valor é texto, ou `0x`
seguido de dígitos hexadecimais, ou `0s` seguido de base64. Aspas em volta de um valor o mantêm como texto.

## Links

`Shift+F5` cria links para a seleção no diretório que você indicar.

![A caixa Criar link: onde fica o link, simbólico ou físico, e a opção Link relativo](shots/links.svg)

- *Link simbólico* cria um pequeno arquivo que contém o caminho do original. Pode apontar para um diretório e para
  outro disco.
- *Link físico* dá a um arquivo um segundo nome. Funciona só com arquivos, e só no mesmo sistema de arquivos.
- *Link relativo* grava o caminho relativo ao link, de modo que o link e o original possam ser movidos juntos. Vale
  só para links simbólicos.

*Arquivo > Links* tem mais: editar para onde um link aponta, tornar links relativos ou absolutos, marcar links
quebrados e mostrar todos os nomes que um arquivo com links físicos tem.

### Alterar para onde os links apontam

*Arquivo > Links > Editar destino do link* altera os links simbólicos selecionados.

- Com um link selecionado, uma linha contém o destino dele para você editar. *Link relativo* grava o novo destino
  relativo ao link.
- Com vários, *Buscar* e *Substituir por* alteram a mesma parte de cada destino, que é o que uma árvore que foi
  movida precisa.

*Tornar relativo* e *Tornar absoluto* reescrevem o destino de cada link selecionado da outra forma, chegando ao mesmo
arquivo. *Selecionar links quebrados* marca no painel todos os links que não apontam para lugar nenhum: os marcados
com `!` na listagem quando ela não mostra ícones.

### Todos os nomes de um arquivo

Um arquivo com links físicos tem vários nomes, talvez em diretórios diferentes. *Arquivo > Links > Mostrar links
físicos* encontra todos os nomes que o arquivo sob o cursor tem no seu sistema de arquivos e os lista no painel, como
[Localizar arquivo](panels.md#localizar-arquivo) lista o que encontrou; `Enter` em `..` volta. Diretórios que você não pode
ler são pulados, então podem ser encontrados menos nomes do que o arquivo tem. A coluna *Links* da vista detalhada
mostra quantos nomes um arquivo tem.

## Dividir e juntar

*Arquivo > Dividir/juntar* atua sobre o arquivo sob o cursor, e o nome do arquivo decide qual das duas coisas faz.

### Dividir

Qualquer arquivo comum é dividido em partes chamadas `NAME.001`, `NAME.002` e assim por diante, no diretório que você
indicar.

![A caixa Dividir arquivo: onde ficam as partes, o tamanho de uma parte e a opção do arquivo de soma](shots/split.svg)

- *Tamanho* é o tamanho de cada parte: um número de bytes, ou um número seguido de `K`, `M` ou `G`, como `100M` ou
  `1.44M`.
- *Gravar arquivo de soma (.crc)* grava também `NAME.crc`, que contém o nome, o tamanho e a soma de verificação do
  arquivo. Com ele, o arquivo juntado pode ser verificado.

Um arquivo que não é maior que uma parte não é dividido. Total Commander, Double Commander e 7-Zip conseguem juntar
essas partes.

### Juntar

Numa parte (`NAME.001`) ou no `NAME.crc` de um conjunto, o comando remonta o arquivo no diretório que você indicar.
Ele lê as partes em ordem até faltar uma. Com um arquivo `.crc`, também verifica o resultado; se a soma de
verificação não confere, o arquivo é mantido e você é avisado.

## Codificar e decodificar UU

A codificação UU transforma qualquer arquivo em texto simples que pode ser enviado onde só texto é permitido.

### Codificar

`Ctrl+F7` codifica o arquivo sob o cursor em `NAME.uue`. Um arquivo grande é gravado em seções, um arquivo para cada.

![A caixa Codificar UU: o arquivo a gravar, os prefixos, o nível de verificação, as linhas por seção e os fins de linha](shots/uu-encode.svg)

- *Prefixos* acrescentam linhas antes dos dados: a data e a hora do arquivo, a tabela de caracteres usada e
  estatísticas.
- *Nível de verificação* acrescenta somas de verificação para que danos possam ser encontrados na decodificação:
  nenhuma, do arquivo inteiro, de cada seção, de cada linha, ou a de 64 bits.
- *Linhas por seção* é quantas linhas de dados vão numa seção.
- *Formato de destino* escolhe como as linhas terminam: como no DOS ou como no UNIX.

### Decodificar

`Ctrl+F8` decodifica o arquivo sob o cursor no diretório que você indicar. Um arquivo pode conter vários arquivos
codificados e suas seções em qualquer ordem.

- *Verificar arquivos existentes* pergunta antes de substituir um arquivo que já está lá.
- *Mostrar mensagens de erro* mostra cada erro encontrado nos dados.
- *Salvar arquivos danificados* grava um arquivo mesmo quando seus dados estavam danificados.

## Somas de verificação

Uma lista de somas de verificação contém um resumo (digest) de cada arquivo, para que os arquivos possam ser
verificados mais tarde quanto a danos ou alterações.

![A caixa Calcular somas de verificação: cinco algoritmos, uma lista ou uma lista por arquivo, e o nome da lista](shots/checksums.svg)

*Arquivo > Codificação > Somas de verificação > Calcular* calcula o hash dos arquivos marcados e de tudo o que há
dentro de um diretório marcado.

- *Algoritmo* é *MD5*, *SHA-1*, *SHA-256*, *SHA-512* ou *BLAKE2b*.
- *Uma lista para todos* grava uma lista, com o nome dado na linha *Arq. de lista*. *Uma lista por arquivo* grava uma
  lista ao lado de cada arquivo.

*Verificar* lê as listas marcadas, ou a lista sob o cursor, calcula de novo o hash dos arquivos que elas nomeiam e
informa quantos conferiram. Os arquivos que não conferiram, ou que estão faltando, são listados em *Problemas*.

As listas são as que `md5sum`, `sha256sum` e seus parentes gravam e verificam, de modo que um lado pode verificar as
do outro. O algoritmo de uma lista é reconhecido pelo nome, como `.sha256sum`, `.sha256` ou `SHA256SUMS`, e, fora
isso, pelo comprimento dos seus resumos.

## Criptografia

*Arquivo > Codificação > Criptografia* criptografa e descriptografa arquivos com o GnuPG (`gpg`) ou o `age`. Um
programa que não está instalado aparece esmaecido.

![A caixa Criptografar arquivos: o programa, uma frase-senha ou as chaves dos destinatários, e duas opções](shots/encryption.svg)

*Criptografar* atua sobre os arquivos marcados e tudo o que há dentro de um diretório marcado. Cada arquivo é gravado
ao lado de si mesmo como `NAME.gpg` ou `NAME.age`.

- *Programa* é *GnuPG (gpg)* ou *age*.
- *Criptogr. com* uma *Frase-senha*, digitada duas vezes, ou com as *Chaves dos destinatários*. Os destinatários são
  separados por espaços: IDs ou impressões digitais de chaves para o gpg, chaves ou arquivos de chaves para o age.
  *Chaves* escolhe entre as chaves do gpg.
- *Armadura ASCII* grava os arquivos criptografados como texto; o gpg os chama de `NAME.asc`.
- *Excluir originais* remove cada arquivo depois que sua cópia criptografada é gravada.

*Descriptografar* atua sobre os arquivos criptografados marcados, ou o que está sob o cursor, e grava cada um de
volta ao lado de si mesmo, com o nome sem a terminação. Uma frase-senha é pedida só quando um arquivo precisa de uma,
e uma única vez para todos.

## Converter texto

*Arquivo > Codificação > Converter texto* reescreve os arquivos de texto marcados, ou o que está sob o cursor, em
outra codificação ou com outros fins de linha. Cada arquivo é alterado no lugar.

![A caixa Converter arquivos de texto: a codificação a gravar, como ler outros arquivos e os fins de linha](shots/convert-text.svg)

- *Codificação* é a codificação em que os arquivos são gravados.
- *Ler não UTF-8 como* é a codificação suposta para um arquivo que não é UTF-8 e não tem marca de ordem de bytes. Sem
  nenhuma escolhida, esse arquivo é deixado como está.
- *Fins de linha*: *Manter os de cada linha*, *LF (Unix)*, *CRLF (DOS, Windows)* ou *CR (Mac clássico)*.
- *Manter datas dos arquivos* dá a cada arquivo reescrito a data que ele tinha.

Um arquivo que parece binário, um cujo texto a codificação escolhida não consegue gravar e um arquivo muito grande
são deixados como estão, e você é informado do motivo. Um arquivo que sairia inalterado não é gravado.

## Abrir com

*Arquivo > Abrir com* abre o arquivo sob o cursor num dos aplicativos da área de trabalho, escolhido numa lista dos
que tratam o tipo dele, o habitual primeiro.

- *Outros aplicativos* lista todos os outros aplicativos instalados.
- *Definir como padrão* escolhe o aplicativo em que o tipo será aberto daqui em diante, e não abre nada.
- *Comando* pede uma linha de comando sua. `!.!` nela representa o arquivo; sem isso, o nome do arquivo vai no
  final. O comando é executado no console, e cada extensão mantém um histórico dos comandos usados.

Isso precisa do `gio` da área de trabalho ou das ferramentas do KDE; veja *Integração com o desktop* na página
[Comunicações](settings.md#comunicações) das configurações. Um arquivo num servidor é baixado primeiro. O que um
aplicativo altera não é enviado de volta; o que um *Comando* altera é, quando o comando termina.

`Enter` num arquivo que nenhuma entrada de `extensions.ini` trata também o abre no aplicativo da área de trabalho,
enquanto *Passar outros ao desktop* estiver marcado na página [Painéis de arquivos](settings.md#painéis-de-arquivos).

## Imprimir

`Ctrl+F9`, ou *Arquivo > Imprimir*, imprime os arquivos selecionados depois de perguntar. Eles vão para a impressora
do sistema através do `lp`, ou do `lpr` onde não houver `lp`, que imprimem em `$PRINTER` ou na impressora padrão. Os
diretórios são pulados, e cada arquivo é desmarcado assim que é enviado à impressora. O editor imprime seu texto com
`F8`.
