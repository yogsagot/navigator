# Utilidades

## Lista de procesos

*Utilidades > Lista de procesos* mostra os procesos en execución.

![A xanela Lista de procesos: oito procesos co seu usuario, estado, uso da CPU, memoria e orde](shots/process-list.svg)

| Tecla | Que fai |
|---|---|
| Escribir, `F4` | Filtrar a lista aos procesos cuxa orde, nome, usuario ou número conteña o texto; `Esc` bórrao |
| `Ctrl+T` | Mostrar os procesos como unha árbore de pais e fillos |
| `Ctrl+H` | Mostrar só os seus propios procesos |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Ordenar por número, usuario, estado, carga da CPU, memoria, orde |
| `Left`, `Right` | Desprazar as ordes longas |
| `F3` | Mostrar os detalles dun proceso |
| `F7` | Enviar un sinal que escolla |
| `F8`, `Del` | Rematar o proceso, despois de preguntar |
| `Ctrl+R` | Ler a lista de novo |

Un clic no título dunha columna ordena por ela. Cando se rexeita un sinal por falta de permiso, ofrécese enviala
como root.

## Servizos

*Utilidades > Servizos* lista os servizos do sistema e contrólaos, mediante systemd, OpenRC, runit ou SysVinit.

![A xanela Servizos: sete unidades co seu estado e se se inician co arranque](shots/services.svg)

| Tecla | Que fai |
|---|---|
| `Enter` | Mostrar os detalles dun servizo |
| `F3` | Mostrar o seu rexistro e seguilo |
| `F4` | Editar a súa configuración |
| `F5`, `F6`, `F7` | Iniciar, reiniciar, recargar |
| `F8`, `Del` | Parar, despois de preguntar |
| `Ctrl+E`, `Ctrl+D` | Activar e desactivar o inicio co arranque |
| `Ctrl+U` | Mostrar os seus propios servizos |
| `Ctrl+A` | Mostrar unidades de todos os tipos |
| `Ctrl+S` | Filtrar a lista |
| `Ctrl+R` | Ler a lista de novo |

Cambiar un servizo do sistema adoita precisar root, que se lle ofrece.

## Monitor do sistema

*Utilidades > Monitor do sistema* mostra a carga de cada procesador, a memoria e o swap en uso, e as temperaturas
e as velocidades dos ventiladores que informa a máquina.

![A xanela Monitor do sistema: unha barra por procesador, a memoria e o swap, e dúas temperaturas](shots/system-monitor.svg)

## Editar o contorno

*Utilidades > Editar o contorno* mostra as variables de contorno que se lles dan aos programas iniciados desde
Navigator, e permite cambialas.

![O Editor de variables de contorno: as variables nunha lista e o valor da que está baixo o cursor](shots/environment.svg)

- *Variables* lista os nomes. O valor da que está baixo o cursor está na liña *Valor*, onde se pode editar.
- *Renomear* dálle outro nome á variable.
- *Engadir* engade unha variable nova.
- *Eliminar* quita a variable que está baixo o cursor.
- *OK* conserva os cambios; *Cancelar* descártaos todos.

Os cambios chegan desde ese momento aos programas que inicia Navigator: o visor e o editor externos, as ordes do menú
de usuario e o shell da consola. Duran ata que saia de Navigator.

## Información do sistema

*Utilidades > Información do sistema* mostra como é a máquina: a *Placa base* e o procesador, as *Unidades de disco*,
a *Memoria*, e en *Outros* o sistema, o seu núcleo, o nome do equipo e canto tempo leva en marcha.

![A caixa Información do sistema: a placa base, os discos, a memoria e o sistema](shots/system-information.svg)

## Calendario

*Utilidades > Calendario* mostra un mes, co día de hoxe marcado. Baixo as semanas, o día que está baixo o cursor
escríbese co formato de data da configuración de [País](settings.md#país).

![A xanela Calendario co mes de xaneiro de 2026](shots/calendar.svg)

| Tecla | Que fai |
|---|---|
| Frechas | Moverse de día en día |
| `PgUp`, `PgDn` | O mes anterior e o seguinte |
| `Ctrl+PgUp`, `Ctrl+PgDn` | O ano anterior e o seguinte |
| `M`, `Y` | Escoller un mes, ou un ano, nunha lista |
| `T` | Ir a hoxe; tamén o botón *Ir á data actual* |
| `C` | Alternar entre o outro calendario e o gregoriano |
| `Esc` | Pechar o calendario |

O menú *Calendario* ten as mesmas ordes e dúas máis. *Tipo de calendario* mostra o mes noutro calendario,
como o hebreo, o islámico ou o persa. *Vista calendario* indica o que se mostra xunto ao mes gregoriano:
só o seu mes, o día escrito nel baixo o mes gregoriano, o seu mes co día gregoriano escrito debaixo, ou os dous
meses un ao lado do outro.

## Táboa de caracteres

`Ctrl+B`, ou *Utilidades > Táboa de caracteres*, atopa un carácter e escríbeo onde está o cursor.

![A caixa Táboa de caracteres: os bloques á esquerda, os caracteres de Basic Latin, e o nome e os códigos do escollido](shots/character-table.svg)

- *Buscar* atopa caracteres polo nome, como `arrow` ou `euro`.
- A lista da esquerda escolle un grupo de caracteres, e a liña que ten debaixo reduce os grupos por nome.
- A grade da dereita mostra o grupo. O carácter que está baixo o cursor descríbese abaixo.
- *Inserir* escribe o carácter, e *Copiar* ponno no portapapeis.

Nun terminal configurado con caracteres ASCII simples, a táboa é a *Táboa ASCII* de DOS Navigator: 256 caracteres,
co código do que está baixo o cursor en decimal e en hex.

## SmartPad

`Alt+Q`, ou *SmartPad* no menú `≡`, abre un bloc de notas que se conserva dunha sesión á seguinte. Cada vez que
se abre, engade ao final unha liña coa data e a hora e pon o cursor debaixo dela, de modo que o bloc se le como un
diario. É unha xanela de [editor](editor.md), e gárdase só cando se pecha.

## O menú do sistema

O menú `≡`, no extremo esquerdo da barra de menú, ten o que pertence a Navigator no seu conxunto.

| Entrada | Que fai |
|---|---|
| *Acerca de* | Mostra a versión, a licenza e o autor |
| *Paleta de ordes* | Atopa calquera [orde](windows.md#paleta-de-ordes) con poucas das súas letras |
| *Redebuxar a pantalla* | Pinta de novo toda a pantalla, sobre o que outro programa deixase nela |
| *Descanso da pantalla* | Inicia agora o protector de pantalla |
| *Captura de pantalla*, `Shift+Alt+Ins` | Copia un rectángulo da pantalla ao portapapeis |
| *Pantalla de usuario*, `Alt+F5` | Mostra a [consola](console.md#a-consola) ata que se prema unha tecla |
| *Xanela de saída*, `Ctrl+O` | Aparta as xanelas para escribir na consola, e devólveas |
| *SmartPad*, `Alt+Q` | Abre o [bloc de notas](#smartpad) |
| *Papeleira si/non* | Mostra ou oculta a papeleira sobre a que se soltan os ficheiros para eliminalos |
| *Xogos > Tetris e Pentix*, `Alt+F9` | Abre [o xogo](game.md) |

`Alt+X` sae de Navigator. Pregunta primeiro; *Non preguntar máis* na pregunta, ou *Confirmar a saída* na páxina
[Confirmacións](settings.md#confirmacións), desactiva a pregunta.
