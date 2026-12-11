# Plugins

Um plugin é código escrito por alguém que não os autores do Navigator, que o Navigator carrega ao iniciar. Um plugin
pode acrescentar comandos, itens de menu, janelas, configurações, colunas de painel, conexões e formatos de arquivo
compactado, ou recusar uma operação (um plugin pode, por exemplo, impedir que certos arquivos sejam apagados). Os
plugins não fazem parte do DOS Navigator, que não tinha nenhum.

**Um plugin é executado com os seus direitos**: ele pode ler e alterar tudo o que você pode. Instale plugins do
catálogo, cujos plugins alguém leu, ou de pessoas em quem você confia.

Toda mudança nos plugins entra em vigor na próxima vez que o Navigator inicia. O Navigator nunca carrega nem
descarrega um plugin enquanto está em execução.

## Onde os plugins acrescentam aos menus

Os plugins não alongam os menus do Navigator. Um jogo fica em `≡ > Jogos`, que toma o lugar de *Jogo* assim que um
plugin de jogo é instalado, com o jogo do próprio Navigator em primeiro lugar. O que um plugin acrescenta a outro menu
fica no submenu *Plugins* desse menu (`Utilitários > Plugins`, `Disco > Plugins`), assim como o que ele acrescenta a um
menu do clique direito fica no submenu *Plugins* desse menu. Cada um só aparece quando algum plugin colocou algo nele.

Um recurso que fazia parte do Navigator antes de se tornar um dos [plugins do próprio Navigator](#os-plugins-do-próprio-navigator) mantém o seu
antigo lugar: *Arquivo > Projetos*, *Arquivo > Codificação > Criptografia*, *Editor > Opções > Pré-visualização ao lado*, *Editor > Servidor de linguagem*, *Disco > Tamanhos de diretórios*, e os
itens de *Utilitários > Conexão* e *Utilitários > Shell remoto*.

## Os plugins do próprio Navigator

Os autores do Navigator também escrevem estes plugins, mas eles não fazem parte dos pacotes do Navigator: instale um
pelo [catálogo](#o-catálogo) ou com `nav plugin install ID`. Depois de instalado, o manual dele aparece em *Plugins*,
no fim do sumário da Ajuda.

| Plugin | O que acrescenta |
|---|---|
| `ftp`, `smb`, `s3`, `rclone` | Servidores FTP e FTPS, compartilhamentos do Windows e do Samba, Amazon S3 e armazenamento compatível, e todos os remotos que o rclone tem |
| `containers`, `k8s` | Contêineres Docker e Podman, dispositivos Android via adb, pods do Kubernetes |
| `documents` | reStructuredText, PDF, EPUB, Word, OpenDocument e outros mostrados como uma página pelo `F3` |
| `encryption` | *Arquivo > Codificação > Criptografia*, com GnuPG ou age |
| `dirsizes` | *Disco > Tamanhos de diretórios*: o que ocupa o espaço sob um diretório |
| `preview` | *Editor > Opções > Pré-visualização ao lado*: Mostrar um texto Markdown ou HTML renderizado ao lado dele |
| `lsp` | *Editor > Servidor de linguagem*: Abrir o texto no servidor de linguagem que o lsp.ini indica para ele |
| `api` | *Utilitários > Plugins > Cliente API*: requisições HTTP enviadas e guardadas como o Bruno as guarda, com ambientes e histórico; importação de Postman, OpenAPI e cURL |
| `irc` | *Utilitários > Plugins > Cliente IRC*: IRC como o mIRC o fala, uma aba para cada canal e conversa privada, com registros e transferências de arquivos por DCC |
| `projects` | *Arquivo > Projetos*: a árvore de uma pasta ao lado do editor, os arquivos dela em abas |
| `processes`, `services` | A lista de processos e o monitor do sistema; os serviços do sistema |
| `git`, `vcs` | O log, os commits e os branches do git; letras de estado para git, Mercurial, Subversion e Jujutsu |

O catálogo lista o resto: backups, snapshots, cofres, etiquetas, fotos, música, ferramentas de PDF, um tocador de
música, tarefas do cron, um compartilhamento web, um assistente e jogos.

## A caixa Plugins

`Opções > Plugins` lista cada plugin, com a sua versão e o seu estado:

| Estado | O que significa |
|---|---|
| Em execução | Carregado e funcionando |
| Desligado | Desabilitado; o Navigator não o carrega |
| Falhou | Ele gerou um erro ao ser carregado ou iniciado, e foi deixado de fora. As linhas abaixo da lista dizem por quê, primeiro; [`Por quê`](#quando-um-plugin-falha) mostra o relatório inteiro |
| Para outro Navigator | Foi escrito para outra versão do Navigator, ou da sua interface de plugins, e não é carregado |
| Ligado ao reiniciar, Desligado ao reiniciar, Removido ao reiniciar, *versão* ao reiniciar | Uma mudança que espera o Navigator iniciar de novo |

As linhas abaixo da lista falam do plugin sob o cursor: por que ele falhou ou foi deixado de fora, se for o caso,
depois a sua descrição, a sua categoria e etiquetas, e então de onde ele vem: instalado pelo Navigator, instalado com
pip, ou um diretório em `plugins/` ao lado de `navigator.ini`.

| Botão | O que faz |
|---|---|
| Habilitar, Desabilitar | Liga ou desliga o plugin a partir do próximo início. Isso é escrito em `navigator.ini`, sob `[plugins]` |
| Remover | Remove um plugin que o Navigator instalou, e pergunta se também deve remover as configurações dele, as tabelas dele no banco de dados e os arquivos dele. Um plugin instalado com pip é removido com pip; um em `plugins/`, apagando o diretório dele |
| Instalar | Instala um plugin a partir de um arquivo ou de um endereço (veja abaixo) |
| Catálogo | Abre [o catálogo](#o-catálogo) |
| Configurar | Abre a página do plugin em `Opções > Configurações`, para um plugin em execução que tenha uma |
| Por quê | Para um plugin que falhou ou foi deixado de fora: [por quê](#quando-um-plugin-falha), por inteiro |
| Reiniciar | Inicia o Navigator de novo, mantendo as janelas na área de trabalho, para que as mudanças entrem em vigor. Pergunta sobre textos não salvos e trabalho em segundo plano como ao sair |
| Fechar | Fecha a caixa. O que os botões fizeram é mantido |

## Quando um plugin falha

`Por quê` abre uma caixa com o motivo da falha do plugin e, abaixo dele, o relatório que o Navigator escreveu em
`errors.log` (ao lado do seu banco de dados) quando o plugin gerou um erro ao ser importado, registrado ou iniciado: o
erro e as linhas de código de onde ele veio, sendo a última linha o próprio erro. `Copiar` põe o motivo e o relatório
na área de transferência, para enviar a quem mantém o plugin. Um plugin deixado de fora antes de qualquer código dele
ser executado (o seu `plugin.toml` não pôde ser lido, ou ele é para outro Navigator) não tem relatório: o motivo é
tudo o que há.

Motivos comuns:

| Motivo | O que fazer |
|---|---|
| `loading: ModuleNotFoundError: No module named ...` | O plugin precisa de uma biblioteca que não está instalada. Reinstale-o pelo catálogo, que instala o que ele precisa, ou instale a biblioteca |
| `... is not an installed package` | Um ponto de entrada nomeia um pacote que o Python não encontra: um plugin removido com pip, mas não por completo. Reinstale-o ou remova-o com pip |
| `... has the id` | Dois plugins têm o mesmo id; o primeiro encontrado é carregado e o outro deixado de fora |

## O catálogo

`Catálogo` lê o índice de plugins, a lista de plugins que os mantenedores do Navigator leram, e os mostra numa grade
tão grande quanto a tela permite. Digite em `Localizar` (ou simplesmente digite na grade) para manter os plugins que
têm cada palavra digitada no nome, na descrição ou nas etiquetas. `Categoria` mantém os de um tipo: arquivos e
unidades, visualizadores e documentos, desenvolvimento, sistema, multimídia, produtividade, IA, jogos, ou todos. Cada
linha mostra:

| Coluna | O que mostra |
|---|---|
| Estado | *Instalado*, *Atualização* (saiu uma versão mais nova que a sua), *Indisponível* (nenhuma versão serve para este Navigator, Python ou computador), ou nada: não instalado |
| Plugin, Nome | O id do plugin e o seu nome |
| Categoria | Que tipo de plugin é (numa tela larga o bastante; senão, é mostrado abaixo da grade) |
| Mais recente | A sua versão mais nova que serve para este Navigator, Python e computador |
| Instalado | A versão que você tem, se houver |
| Descrição | O que ele faz (numa tela larga o bastante; senão, é mostrado abaixo da grade) |

Os plugins instalados são desenhados na cor de destaque da lista, as atualizações em negrito e os indisponíveis
esmaecidos. Clique no título de uma coluna para ordenar por ela, e de novo para inverter. A linha acima da grade conta
os plugins listados, quantos estão instalados e quantos têm uma atualização. Abaixo da grade fica a descrição do
plugin sob o cursor, a sua categoria e etiquetas, e o que está instalado dele.

O botão ao lado diz o que vai fazer: `Instalar` instala a versão adequada mais nova, `Atualizar` substitui a sua
versão por ela, e ele mostra `Instalado` (e não faz nada) quando você tem a mais recente. Um clique duplo numa linha,
ou Enter sobre ela, faz o mesmo. O catálogo continua aberto, com a linha passando a *Instalado*, para que você possa
seguir para o próximo plugin. `Atualizar todos`, no topo, atualiza cada plugin que tenha uma atualização, um após o
outro sob uma barra de progresso; `Cancelar` para assim que o plugin sendo instalado termina, e um plugin que falha é
informado no fim enquanto os demais ainda são atualizados. O que é instalado roda a partir do próximo início do
Navigator: fechar o catálogo volta à caixa Plugins, onde `Reiniciar` faz isso.

Cada plugin e cada biblioteca de que ele precisa é baixado e conferido com a soma de verificação que o índice dá; um
arquivo que difere é recusado. O índice é assinado, e o Navigator verifica a assinatura quando o `gpg` está instalado.
Quando a linha no rodapé do catálogo diz que o índice não foi verificado, o Navigator não pôde verificá-lo, e confia
na conexão segura e nas somas de verificação.

## Instalar a partir de um arquivo

`Instalar` pede o wheel de um plugin (um arquivo `.whl`), um `.zip` do seu pacote, ou um endereço `https://` de
qualquer um deles. Ninguém revisou um plugin instalado desta forma, por isso o Navigator pergunta antes de
instalá-lo.

## Pela linha de comando

O comando `nav plugin` faz o mesmo sem abrir o Navigator:

```
nav plugin list                    cada plugin e o seu estado
nav plugin search WORDS            os plugins do catálogo com essas palavras (--category ID: de um tipo)
nav plugin install NAME            um plugin do catálogo (NAME==VERSION para uma versão específica)
nav plugin install FILE.whl        um plugin de um arquivo ou de um endereço https://, depois de perguntar
nav plugin update                  versões mais novas do que o catálogo instalou
nav plugin disable NAME            e enable
nav plugin remove NAME             --purge também remove as suas configurações, tabelas e arquivos
nav plugin info NAME               o que o plugin diz de si mesmo, e onde está
```

`nav --no-plugins` inicia o Navigator sem nenhum plugin, o que ajuda quando um plugin impede o Navigator de
funcionar.

## Onde os plugins ficam guardados

O Navigator guarda os plugins que instala em `~/.local/share/navigator/plugins/` (sob `$XDG_DATA_HOME` quando ela
está definida), e os arquivos próprios de um plugin em `~/.local/share/navigator/plugin-data/`. O Navigator não
carrega nenhum plugin de um diretório que outro usuário possa alterar. As páginas de ajuda de um plugin aparecem na
página de sumário desta ajuda, em *Plugins*.
