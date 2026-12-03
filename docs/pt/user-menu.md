# O menu do usuário e as associações de arquivos

## O menu do usuário

`F2` abre um menu com os seus próprios comandos. O Navigator procura um arquivo chamado `.navigator-menu.ini` no
diretório do painel e em cada diretório acima dele; esse é o menu *local*. Quando não há nenhum, ele usa o
*global*, `menu.ini` no diretório de configuração do Navigator.

![O menu do usuário que acompanha o Navigator: quatro comandos e cinco submenus](shots/user-menu.svg)

No menu, `F2` alterna entre o menu local e o global, e `F4` abre no editor o que está sendo mostrado.
*Opções > Definição do menu global* e *Definição do menu local* também os editam.

### Escrever um menu

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` é um item. Linhas recuadas abaixo dele são mais comandos do mesmo item.
- `[Name]` começa um submenu, e `[Name/Inner]` um submenu dentro dele.
- Uma linha só com `-` é um separador.
- `~` antes de uma letra faz dela a tecla de atalho do item. Uma legenda que começa com `F1` a `F12` e um espaço é
  escolhida com essa tecla.

Estes representam o arquivo sob o cursor no painel ativo:

| Você escreve | Vira |
|---|---|
| `!` | O nome sem a extensão |
| `.!` | A extensão, com o ponto |
| `!.!` | O nome inteiro |
| `!\` | O diretório, terminando em `/` |
| `!/` | O diretório, sem a `/` final |
| `!!` | Um `!` |

Os mesmos com `$` no lugar de `!` representam o arquivo do outro painel; por isso, escreva `$$` para um `$` seu.
`%1` é um arquivo que lista os nomes marcados do painel ativo, e `%2` os do outro painel.

`%3` a `%9` são palavras que lhe são pedidas quando o item é executado. Uma linha `<Title` dá um título à pergunta,
e `<=text` preenche uma resposta inicial.

Os nomes são postos entre aspas para o shell onde for preciso, então não ponha aspas em volta deles. Os comandos
são executados no shell do console, como se você os tivesse digitado.

## Associações de arquivos

Mais cinco arquivos no diretório de configuração dizem como cada tipo de arquivo é tratado. Cada um tem uma seção
por máscara de arquivo.

| Arquivo | O que decide | Editado em |
|---|---|---|
| `extensions.ini` | O que `Enter` executa para um arquivo | *Opções > Editar extensões* |
| `viewers.ini` | O que `F3` executa no lugar do visualizador | *Opções > Visualizadores* |
| `editors.ini` | O que `F4` executa no lugar do editor | *Opções > Editores* |
| `quickrun.ini` | O que `Ctrl+Shift+F1` a `Ctrl+Shift+F10` executam | *Opções > Editar execução rápida* |
| `highlight.ini` | Como o editor e o visualizador colorem um arquivo, e as opções do editor para ele | *Opções > Editar realce* |

`Alt+F3` sempre usa o visualizador do próprio Navigator. `Alt+F4` usa o programa de `editors.ini` enquanto `F4`
usa o editor do Navigator, e vice-versa; veja [o editor](editor.md#abrindo-um-arquivo). Cada arquivo é escrito com
exemplos na primeira vez em que o Navigator é iniciado. `highlight.ini` é descrito em [Realce de
sintaxe](editor.md#realce-de-sintaxe).
