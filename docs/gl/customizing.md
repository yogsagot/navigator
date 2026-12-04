# Teclas e cores

## Atallos de teclado

*Opcións > Configuración > Atallos de teclado* cambia que tecla fai que. As teclas están listadas en seccións, unha por cada lugar onde funcionan: en todas partes, o xestor de ficheiros, o editor, o visor, as caixas de diálogo e así por diante.

![A caixa Atallos de teclado: as seccións á esquerda, as ordes dunha delas coas súas teclas, e os botóns á dereita](shots/key-bindings.svg)

Escolla unha orde e prema a tecla que quere para ela.

*Gardar* escribe o conxunto completo nun ficheiro, e *Cargar* le un. Navigator vén con catro conxuntos: o seu predeterminado, e conxuntos segundo WordStar, DOS Navigator 1.51 e Emacs.

Os atallos gárdanse en `keybindings.ini` no directorio de configuración. As teclas que moven o cursor nas listas e no texto son fixas.

## Cores

*Opcións > Cores* cambia as cores do tema en uso.

![A caixa Cores: o grupo Panel de ficheiros escollido, os seus elementos, as cores de primeiro plano e de fondo, os atributos e unha mostra do texto](shots/colors.svg)

- *Grupo* e *Elem.* escollen o que se colorea.
- *Prim. plano* e *Fondo* escollen entre as dezaseis cores; as liñas ao seu carón aceptan calquera cor, como nome ou como `#rrggbb`.
- As cinco caixas establecen negrita, tenue, cursiva, subliñado e inverso. Unha caixa que mostra `?` deixa o atributo como o herda o elemento.

A pantalla segue os cambios mentres os fai. *OK* conserva os cambios para este tema; *Cancelar* devolve todo ao seu estado.

*Gardar paleta* garda as cores como un tema propio, que `--theme` e *Cargar paleta* atopan despois. *Cargar paleta* toma as cores doutro tema.

Para usar outro tema, inicie Navigator con `--theme NAME`; `--list-themes` nomea os temas.
