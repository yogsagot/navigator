# Servidors de llenguatge

Un servidor de llenguatge és un programa que entén un llenguatge -- Python, C, Rust, Go, TypeScript i altres -- i diu què
no va bé en un text mentre s'escriu. Amb *Editor > Opcions > Servidor de llenguatge* activat, l'editor obre el text al
servidor per al seu tipus de fitxer, li envia el que escriviu, i subratlla el que el servidor informa. Amb *Números de
línia* activat, una marca al costat del número mostra la línia: un error, un avís o una nota.

El servidor també coneix els noms del text: on es defineix cadascun, on s'usa, i què és.

| Tecla | Què fa |
|---|---|
| `Alt+Down` | Va al problema següent, i en acabar torna al primer; el seu missatge es mostra de passada |
| `Alt+Up` | Va a l'anterior |
| `F12` | Va on es defineix el nom que hi ha sota el cursor, obrint-ne el fitxer si és un altre -- en un projecte (el connector *projects*), en una pestanya de la finestra del projecte; si hi ha diversos llocs s'ofereixen en un quadre |
| `Shift+F12` | Tots els llocs on s'usa el nom que hi ha sota el cursor, en un quadre; trieu-ne un per anar-hi |
| `Ctrl+Alt+Left` | Torna al lloc des d'on es va fer l'últim `F12` o referència; de nou per al d'abans |
| `Ctrl+Shift+I` | Què diu el servidor del nom que hi ha sota el cursor -- el seu tipus, la seva documentació -- al costat, fins a la tecla següent |
| `Ctrl+Space` | Els noms que poden anar al cursor, en un quadre a sota; escriure en redueix la llista, `Enter` posa el triat en lloc del nom començat. Si n'hi ha un de sol, hi va de seguida |
| `Ctrl+Shift+Space` | La crida on és el cursor: els seus paràmetres, destacant el que s'està escrivint |
| `Ctrl+Alt+L` | Disposa el text com ho fa el servidor: sagnats, espais, salts de línia. Amb un bloc marcat, només les seves línies, si el servidor pot |
| `Shift+F6` | Reanomena el nom que hi ha sota el cursor: demana el nom nou, i el canvia a tot arreu on s'usa |
| `Alt+Enter` | Què ofereix fer el servidor aquí -- corregir el problema que hi ha sota el cursor, endreçar les importacions -- en un quadre; trieu-ne una per fer-la |

El que això canvia es canvia a l'editor, mai directament al disc: un fitxer que el canvi toca i que no és obert
s'obre en una finestra pròpia, amb el text canviat i sense desar, de manera que el podeu mirar i desar -- o desfer-ho allà,
un pas per a cada fitxer. Una compleció que necessita una importació també la porta, en el mateix pas de desfer.

Una part ve per si sola mentre escriviu: després d'un `.` s'obre el quadre de noms, i després d'un `(` els paràmetres de la
crida es mostren al costat del cursor i us segueixen d'un a l'altre a mesura que escriviu les comes -- quins caràcters
fan això ho decideix el servidor.

Totes són a *Editor > Servidor de llenguatge* i, amb un clic dret al text, a *Eines del servidor de llenguatge*, amb
*Problemes...* (`Ctrl+Alt+P`), que llista tots els problemes en un quadre perquè en trieu un. Deixar el ratolí sobre una
paraula subratllada també en mostra el missatge. `Ctrl+Shift+I` i `Ctrl+Shift+Space` arriben al Navigator només en un
terminal que parli el protocol de teclat de kitty; en altres, feu servir el menú.

L'opció és desactivada per a un editor nou; *Servidor de llenguatge* a *Opcions > Configuració general > Servidor de llenguatge*
l'activa per a tots. Quin servidor s'executa per a quin fitxer ho diu `lsp.ini`, al costat de `navigator.ini`, que
*Opcions > Edita el fitxer de servidors de llenguatge* obre:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Cada secció és una [màscara de fitxers](../panels.md#màscares-de-fitxers); la primera que coincideix amb el fitxer tria el servidor.
- `command` és la línia d'ordres del servidor. Buit, o `none`, vol dir que no hi ha servidor per a aquests fitxers.
- `language` és el nom del llenguatge tal com el coneixen els servidors.
- `roots` anomena els fitxers o carpetes que marquen la carpeta superior d'un projecte, cercats des de la carpeta del
  fitxer cap amunt. Un servidor s'inicia una vegada per a cada projecte i és compartit per tots els fitxers que hi ha, i
  s'atura un minut després que es tanqui l'últim fitxer.

El fitxer llista els servidors habituals: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` i `jdtls`. No són part del Navigator: instal·leu els que vulgueu. Un que no
és instal·lat es diu una sola vegada, quan un fitxer el demana per primera vegada. Només s'obren en un servidor els
fitxers del disc; un fitxer en una unitat remota o en un arxiu s'edita com abans.
