# Teclas e cores

## Atalhos de teclado

*Opções > Configuração > Atalhos de teclado* muda qual tecla faz o quê. As teclas são listadas em seções, uma para
cada lugar em que funcionam: em toda parte, o gerenciador de arquivos, o editor, o visualizador, as caixas de
diálogo e assim por diante.

![A caixa Atalhos de teclado: as seções à esquerda, os comandos de uma delas com as suas teclas, e os botões à direita](shots/key-bindings.svg)

Escolha um comando e pressione a tecla que você quer para ele.

*Salvar* grava o conjunto inteiro em um arquivo, e *Carregar* lê um. O Navigator vem com quatro conjuntos: o seu
padrão e conjuntos inspirados no WordStar, no DOS Navigator 1.51 e no Emacs.

Os atalhos ficam em `keybindings.ini`, no diretório de configuração. As teclas que movem o cursor nas listas e no
texto são fixas.

## Cores

*Opções > Cores* muda as cores do tema em uso.

![A caixa Cores: o grupo File Panel escolhido, os seus itens, as cores do texto e do fundo, os atributos e uma amostra do texto](shots/colors.svg)

- *Grupo* e *Item* escolhem o que colorir.
- *Prim. plano* e *Fundo* escolhem entre as dezesseis cores; as linhas ao lado deles aceitam qualquer cor, como um
  nome ou como `#rrggbb`.
- As cinco caixas definem negrito, tênue, itálico, sublinhado e inverso. Uma caixa mostrando `?` deixa o atributo
  como o item o herda.

A tela acompanha enquanto você muda as coisas. *OK* guarda as alterações para este tema; *Cancelar* restaura tudo.

*Gravar paleta* salva as cores como um tema próprio, que `--theme` e *Carregar paleta* encontram depois.
*Carregar paleta* aplica as cores de outro tema.

Para usar outro tema, inicie o Navigator com `--theme NAME`; `--list-themes` lista os nomes deles.
