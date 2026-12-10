# Iniciar o Navigator

O comando é `nav`:

```sh
nav [LEFT] [RIGHT] [options]
```

`LEFT` e `RIGHT` são os diretórios em que os dois painéis abrem. Com um só, os dois painéis abrem nele; sem nenhum,
os dois abrem no diretório atual. Qualquer um deles pode ser o endereço de um lugar que não seja o disco, como
`sftp://user@host/dir` ou `trash:///`, ou um que um [plugin](plugins.md) acrescenta, como `ftp://host/`; veja
[Lugares além do disco](drives.md).

Uma opção dada na linha de comando vale só para aquela sessão. Ela prevalece sobre as
[configurações](settings.md) e nunca é gravada nelas.

## Arquivos e lugares

| Opção | O que faz |
|---|---|
| `-e FILE`, `--edit FILE` | Abre o arquivo no [editor](editor.md) logo no início. Repita-a para mais arquivos. Um nome que ainda não existe é criado quando você salva |
| `--config PATH` | Lê e salva as configurações num arquivo diferente de `~/.config/navigator/navigator.ini` |
| `--database PATH` | Guarda os históricos e os favoritos num arquivo diferente de `~/.local/state/navigator/navigator.db` |
| `--version` | Mostra a versão e qual cópia do Navigator está instalada, e sai |

Os arquivos que ficam ao lado de `navigator.ini` -- o [menu do usuário e as associações de
arquivos](user-menu.md), os atalhos de teclado, as paletas -- não mudam de lugar com `--config`: eles continuam em
`~/.config/navigator`.

## Cores e caracteres

| Opção | O que faz |
|---|---|
| `--theme NAME` | Usa outro esquema de cores |
| `--list-themes` | Mostra os nomes dos esquemas de cores, e sai |
| `--palette dos` | Mostra cada cor como a placa VGA do DOS Navigator a mostrava, qualquer que seja o esquema de cores do próprio terminal |
| `--palette terminal` | Deixa as dezesseis cores por conta do esquema de cores do próprio terminal |
| `--reprogram-palette` | Define as dezesseis cores do terminal como as do DOS enquanto o Navigator está em execução, para um terminal que não aceita cores de outra forma |
| `--colors DEPTH` | Quantas cores o terminal mostra: `mono`, `8`, `16`, `256` ou `truecolor`. `auto` se orienta por `$COLORTERM` e `$TERM` |
| `--glyphs SET` | Quais caracteres a fonte do terminal desenha: `ascii` desenha molduras com `+` e `-`, `unicode` desenha caixas, `nerd` acrescenta um ícone ao lado de cada nome de arquivo para uma Nerd Font. `auto` adivinha |
| `--marks LOOK` | A aparência das caixas de seleção e dos botões de opção: `dos` é `[X]` e `(•)`, `brackets` é `[✓]` e `(●)`, `boxes` não tem colchetes |
| `--charset NAME` | O conjunto de caracteres de um terminal que não é UTF-8, como `koi8-r`, `cp866` ou `iso8859-2`. Sem ela, é usado o da localidade |
| `--graphics HOW` | Como o visualizador desenha uma imagem: `kitty`, `sixel`, ou `none` para mostrar os bytes dela. Sem ela, o terminal é consultado |
| `--no-dim-modal` | Deixa o que está atrás de uma caixa de diálogo em cores plenas, em vez de esmaecido; `--dim-modal` volta a esmaecer |

[Teclas e cores](customizing.md#cores) fala mais sobre temas.

## Idioma e direção

| Opção | O que faz |
|---|---|
| `--language CODE` | O idioma das legendas e das mensagens, como `lv`, `ru`, `ja` ou `en`. Sem ela, é usado o *Idioma* das configurações, ou então `$LANG` |
| `--direction auto` | Espelha a tela quando o idioma é escrito da direita para a esquerda, como o hebraico ou o árabe. Sem a opção, vale a *Dir. do texto* das configurações, que começa assim |
| `--direction rtl` | Espelha a tela qualquer que seja o idioma, para que ela se leia da direita para a esquerda |
| `--direction ltr` | Nunca espelha a tela |
| `--bidi app` | O próprio Navigator diagrama o texto da direita para a esquerda antes de enviá-lo. Sem a opção, o terminal é reconhecido e a maneira certa é escolhida |
| `--bidi words` | Cada palavra da direita para a esquerda é enviada invertida, para um terminal como o kitty, que a desvira de novo |

As mesmas escolhas estão na página [Interface](settings.md#interface) das configurações.

## Quando algo dá errado

| Opção | O que faz |
|---|---|
| `--on-error dialog` | Um erro inesperado mostra uma caixa com os detalhes, e você pode continuar |
| `--on-error crash` | Um erro inesperado encerra o Navigator e mostra os detalhes |

Em ambos os casos o erro é acrescentado a `errors.log`, ao lado do banco de dados: em `~/.local/state/navigator`,
ou no diretório indicado por `--database`. A página [Sistema](settings.md#sistema) das configurações tem a mesma
escolha.

## Dentro do Navigator

Digitar `nav` na própria linha de comando do Navigator não inicia uma segunda cópia: ele avisa que o Navigator já
está em execução e que `Ctrl+O` volta para ele.
