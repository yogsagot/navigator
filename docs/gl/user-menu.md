# O menú de usuario e as asociacións de ficheiros

## O menú de usuario

`F2` abre un menú coas súas propias ordes. Navigator busca un ficheiro chamado `.navigator-menu.ini` no directorio
do panel e en cada un dos directorios superiores; ese é o menú *local*. Cando non hai ningún, usa o *global*,
`menu.ini` no directorio de configuración de Navigator.

![O menú de usuario co que vén Navigator: catro ordes e cinco submenús](shots/user-menu.svg)

No menú, `F2` alterna entre o menú local e o global, e `F4` abre no editor o que se está a mostrar.
*Opcións > Definición do menú global* e *Definición do menú local* tamén os editan.

### Escribir un menú

```ini
# A comment
~S~how the file = less !.!

[Archive]
~P~ack this file = tar czf !.tar.gz !.!
-
~L~ist = tar tf !.!
```

- `Caption = command` é unha entrada. As liñas con sangría debaixo dela son máis ordes para a mesma entrada.
- `[Name]` inicia un submenú, e `[Name/Inner]` un dentro del.
- Unha liña só con `-` é un separador.
- `~` antes dunha letra converte esa letra na tecla rápida da entrada. Un rótulo que comeza por `F1` a `F12` e un
  espazo escóllese con esa tecla.

Estes símbolos representan o ficheiro que está baixo o cursor no panel activo:

| Escribe | Convértese en |
|---|---|
| `!` | O nome sen a súa extensión |
| `.!` | A extensión, co seu punto |
| `!.!` | O nome completo |
| `!\` | O directorio, rematado en `/` |
| `!/` | O directorio, sen a `/` final |
| `!!` | Un `!` |

Os mesmos co `$` en lugar de `!` representan o ficheiro do outro panel, así que escriba `$$` para un `$` propio. `%1` é un ficheiro que
lista os nomes marcados do panel activo, e `%2` os do outro panel.

`%3` a `%9` son palabras que se lle piden cando se executa a entrada. Unha liña `<Title` dálle un título á pregunta, e
`<=text` escribe unha resposta de partida.

Os nomes cítanse para o shell onde fai falta, así que non lles poña comiñas. As ordes execútanse no shell da
consola, como se as escribise vostede.

## Asociacións de ficheiros

Outros cinco ficheiros do directorio de configuración din como se trata cada tipo de ficheiro. Cada un ten unha sección
por máscara de ficheiro.

| Ficheiro | Que decide | Edítase desde |
|---|---|---|
| `extensions.ini` | O que executa `Enter` para un ficheiro | *Opcións > Editar ficheiro de extensións* |
| `viewers.ini` | O que executa `F3` en lugar do visor | *Opcións > Visores* |
| `editors.ini` | O que executa `F4` en lugar do editor | *Opcións > Editores* |
| `quickrun.ini` | O que executan `Ctrl+Shift+F1` a `Ctrl+Shift+F10` | *Opcións > Editar ficheiro de execución rápida* |
| `highlight.ini` | Como colorean un ficheiro o editor e o visor, e as opcións do editor para el | *Opcións > Editar ficheiro de realce* |

`Alt+F3` usa sempre o visor propio de Navigator. `Alt+F4` usa o programa de `editors.ini` mentres `F4` usa o editor
de Navigator, e ao revés; vexa [o editor](editor.md#abrir-un-ficheiro). Cada ficheiro escríbese con exemplos
a primeira vez que se inicia Navigator. `highlight.ini` descríbese en [Realce da
sintaxe](editor.md#realce-de-sintaxe).
