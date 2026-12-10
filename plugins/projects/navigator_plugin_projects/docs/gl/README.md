# Proxectos

![Un proxecto: a árbore do seu cartafol á esquerda, dous ficheiros en lapelas e o texto do segundo](shots/project.svg)

*Ficheiro > Proxectos > Abrir...* escolle un cartafol dunha [árbore](../trees.md#cambiar-de-directorio) e ábreo como
proxecto: unha xanela do editor cos ficheiros do cartafol nunha árbore á esquerda e unha lapela para cada ficheiro
aberto enriba do texto. O cartafol pode estar no disco ou en calquera lugar que alcance un panel, como un servidor
SFTP, un arquivo ou un contedor; un ficheiro doutra unidade tráese e devólvese ao gardalo, como fai `F4` alí.

| Tecla ou rato | Que fai |
|---|---|
| `Enter` ou dobre clic sobre un ficheiro da árbore | Abrilo nunha lapela, ou traer a súa lapela ao primeiro plano |
| `Enter` sobre un directorio, `+`, `-` | Abrir ou pechar a póla |
| `Alt+F1` | Pasar entre a árbore e o texto |
| `Ctrl+Tab`, `Ctrl+Shift+Tab` | A lapela seguinte, a anterior |
| Un clic nunha lapela | Amosar o seu ficheiro |
| Un clic no `×` dunha lapela | Pechala; pregunta antes se o texto cambiou |
| Arrastrar unha lapela | Movela ao longo da tira |
| Un clic dereito nunha lapela | *Pechar*, *Pechar todo*, *Pechar as outras* |
| Arrastrar a liña entre a árbore e o texto | Facer a árbore máis ancha ou máis estreita; un dobre clic devólvea ao seu sitio |
| `Ctrl+R`, `Ctrl+H` na árbore | Ler a árbore de novo; amosar ou ocultar os ficheiros de punto |

Cada lapela garda o seu propio cursor, bloque, marcadores e desfacer, e `F2`, a busca e o menú *Editor* actúan sobre a
lapela que se ve. `Ctrl+F2` garda todas as lapelas cambiadas. Pechar a xanela pregunta por cada ficheiro cambiado,
un tras outro.

*Ficheiro > Proxectos > Lista...* lista os proxectos abertos antes, o máis novo primeiro, como o fai a lista de
ficheiros editados antes (`Space` fixa un, `Delete` esquécese del). Un proxecto ábrese de novo como o deixou: as súas
lapelas, a que se ve, o lugar de cada ficheiro, o ancho da árbore e as súas pólas abertas. Os últimos cinco proxectos
abertos aparecen tamén ao final do propio menú *Proxectos*, numerados do `1` ao `5`.
