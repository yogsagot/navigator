<!-- source: a4f4642c6a46 -->
# Limbajul `.nml`

Un document `.nml` declară o singură clasă de widget: proprietățile ei, copiii ei și felul în care sunt așezați,
precum și reacții de o linie la evenimente. Build-ul îl transformă în Python (vedeți [Componente](08-components.md)).
Sintaxa se bazează pe indentare, ca la Kivy; modelul este cel din QML: un arbore de widgeturi ale căror valori de
proprietăți sunt expresii care rămân la zi.

## Un document întreg

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.check_boxes import CheckBoxes
from navml.widgets.dialog.dialog import Dialog
from navml.widgets.dialog.field import Field

#: Ask for a file's new name.
RenameDialog(Dialog):
    #: The name before the rename.
    property old_name: ""

    modal_width: 52
    modal_height: 10
    title: "Rename"

    Field:
        id: entry
        y: 2
        anchors:
            left: 2
            right: 14
        label_text: "~N~ew name"
        label_width: 10

    Button:
        id: browse
        y: 2
        width: 11
        height: 2
        anchors:
            right: 2
        text: "~B~rowse"

    CheckBoxes:
        id: options
        y: 4
        height: 1
        anchors:
            left: 2
            right: 2
        items: ["~K~eep the extension"]
        visible: "." in root.old_name
```

De sus în jos: importuri Python, un comentariu de documentare `#:`, blocul rădăcină care numește clasa și baza ei, o
proprietate declarată, trei linii care setează proprietăți declarate de bază, apoi trei copii, fiecare un bloc
separat.

## Reguli lexicale

- Blocurile se formează prin indentare, cu spații. Un tab este o eroare.
- O linie care se termină cu `:` fără nimic după deschide un bloc.
- O linie logică continuă doar cât timp o paranteză este deschisă, ca în Python.
- `#` începe un comentariu doar când îl urmează un spațiu, sfârșitul liniei sau `:`, așa că `#1e1e2e` într-un bloc
  `style:` este o culoare.
- Liniile `#:` aflate direct deasupra unei declarații, a unei linii de proprietate sau a unui copil sunt
  documentația acestora. Generatorul le copiază în codul Python pe care îl scrie.

```nml
from navml.widgets.dialog.static_text import StaticText

Banner:
    # An ordinary comment: dropped.
    #: The text shown.  Kept: it documents the property.
    property message: ""

    StaticText:
        x: 1
        width: max(0, parent.width - 2)
        text: parent.message
        style:
            bg: #1e1e2e
```

## Importuri și blocul rădăcină

Un document își numește tipurile cu linii Python obișnuite `from ... import ...`, copiate ca atare în modulul
generat. `import *` și `from __future__` sunt refuzate.

Antetul blocului rădăcină numește clasa. `Name(Base):` derivă dintr-o clasă importată; un `Name:` simplu derivă din
[`Widget`](../../reference/navkit/widget.md#widget).

```nml
from navml.widgets.window import Window

#: A window on the desktop.
NotesWindow(Window):
    title: "Notes"
```

- Blocul rădăcină nu primește `id`: în fiecare expresie el este `root`.
- Scrieți un `Banner:` simplu, niciodată `Banner(Widget):`; o bază numită trebuie importată.
- Tipul unui copil trebuie să poată fi construit fără argumente: un bloc copil se compilează în `Type(parent=self)`.

## Copii și id-uri

Un antet cu majusculă în interiorul unui bloc este un widget copil. Un `id` îl face atribut al rădăcinii, accesibil
din fiecare expresie a documentului și din jumătatea Python.

```nml
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.dialog.label import Label

Prompt:
    Label:
        x: 0
        width: 8
        text: "~Q~uery"
        link: query

    InputLine:
        id: query
        x: 9
        width: max(0, parent.width - 9)
```

- Un id este unic în document și nu trebuie să ascundă o proprietate a rădăcinii (`name` este `Widget.name`, deci
  este refuzat).
- În Python, copilul este `prompt.query`.

## Linii de proprietate

`name: expression` setează o proprietate. O expresie care citește ceva reactiv devine o **legare (binding)**: este
evaluată din nou ori de câte ori se schimbă ceea ce a citit.

```nml
from navml.widgets.dialog.static_text import StaticText

Status:
    property count: 0

    StaticText:
        id: line
        width: parent.width
        text: "Nothing" if root.count == 0 else str(root.count)
        visible: parent.height > 0
```

Numele dintr-o expresie se rezolvă în această ordine:

| Nume | Înseamnă |
|---|---|
| `self` | widgetul pe care se află linia |
| `parent` | părintele acelui widget |
| `root` | componenta pe care o declară documentul |
| o proprietate a widgetului însuși (`width`, `text`) | acea proprietate |
| un `id` | acel copil al rădăcinii |
| orice altceva | un nume global: un builtin sau un import |

Un nume simplu înseamnă întâi proprietatea proprie a widgetului: sub un `Label`, `text` este eticheta acestuia chiar
dacă există un `id: text`. Scrieți `root.text` pentru a ajunge la copil.

O linie care nu citește nimic reactiv este o atribuire simplă (`width: 11`). O linie care citește un modul sau un
obiect importat (`SETTINGS.interface.clock`) este legată, deoarece acesta se poate schimba.

## Setat o dată: `name = expression`

`=` în loc de `:` evaluează expresia o singură dată, în timp ce widgetul este construit, și atribuie rezultatul.
Folosiți-l pentru o proprietate pe care widgetul însuși o schimbă mai târziu (calea unui panou, dreptunghiul unei
ferestre), lucru pe care o legare l-ar interzice.

```nml
from navml.widgets.window import Window

#: Opens at a fixed place; the user moves it afterwards.
ToolWindow(Window):
    x = 4
    y = 2
    width = 40
    height = 12
    title: "Tools"
```

Atribuirea peste o legare activă ridică o excepție, așa că nimic din ceea ce navighează o proprietate nu trebuie s-o
lege.

## Declarații

Cinci linii-directivă declară lucruri pe clasa rădăcinii. Toate sunt linii ale blocului rădăcină.

```nml
from navml.widgets.dialog.input_line import InputLine

Search:
    #: A new reactive property, with its default.
    property case_sensitive: False

    #: A property a stylesheet sets: its default, then the other values allowed.
    style_property icons: auto | none

    #: Another name for a child's property, read and written through.
    alias query: entry.value

    #: Override a plain class attribute the base already has.
    class default_height: 1

    #: An event class this component emits, created in the generated module.
    event Submitted

    InputLine:
        id: entry
        width: parent.width
```

- Valorile `property` sunt expresii; tipul se deduce din valoarea implicită.
- Valorile `style_property` sunt valori de foaie de stil, nu Python: `auto | none`, `0`, `true`.
- Țintele `alias` sunt `id.attribute`, la un singur nivel. O legare atribuită printr-un alias este evaluată față de
  widgetul care definește aliasul.
- `class` trebuie să numească un atribut pe care baza îl are deja, iar valoarea lui poate folosi doar importurile.
- `event Submitted` dă clasei o intrare în `emits` și un nume de handler, `on_submitted`. Un eveniment pe care îl
  emite jumătatea Python se declară în schimb în Python, niciodată în ambele.

## Handlere

`on_<event>: statement` pe un widget este un handler de o linie. Singurul său argument este `event`; consumă
întotdeauna evenimentul. `await` este permis.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

AskDialog(Dialog):
    buttons: "none"
    event Picked

    Button:
        id: pick
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~P~ick"
        on_click: await root.emit(Picked())

    Button:
        id: later
        x: 15
        y: 2
        width: 11
        height: 2
        text: "~L~ater"
        on_click: root.close("later")
```

- O linie poate trata doar un eveniment pe care clasa widgetului îl emite (`Button` emite `ClickEvent`, deci
  `on_click`).
- Orice depășește o instrucțiune este o metodă în jumătatea Python, pe care linia o apelează.
- Pentru a porni o casetă de dialog dintr-un handler, transmiteți-o lui `spawn`:
  `on_click: root.spawn(root.edit_link())`. Nu așteptați niciodată (`await`) o casetă de dialog într-un handler.

Fiecare copil cu `id` primește și o metodă `on_<id>_<event>` pentru fiecare eveniment pe care îl emite clasa lui.
Cea generată nu face nimic; suprascrieți-o în jumătatea Python:

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.dialog import Dialog

PathDialog(Dialog):
    Button:
        id: browse
        x: 2
        y: 2
        width: 11
        height: 2
        text: "~B~rowse"
```

```python
# path_dialog.py
from navkit.events import Event
from navml.widgets.dialog.dialog import Dialog


class PathDialog(Dialog):
    async def on_browse_click(self, event: Event) -> bool:
        self.spawn(self.browse())
        return True

    async def browse(self) -> None:
        ...
```

O linie explicită `on_click:` pe acel copil înlocuiește ruta `on_browse_click`.

## Forma inline a copilului

Antetul unui copil își poate purta proprietățile ca argumente cu nume. Fiecare devine linia de proprietate pe care o
reprezintă, așa că rezultatul este același ca în forma de bloc. Un corp poate urma în continuare.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.menu.menu_item import MenuItem
from navml.widgets.menu.menu_line import MenuLine
from navml.widgets.menu.sub_menu import SubMenu
from navml.widgets.window import Window

ViewerWindow(Window):
    SubMenu: text='~V~iew', after='File'
        id: view_menu
        tooltip: "What the viewer shows"
        MenuItem: text='~Z~oom', command=ZoomWindow, key='Alt-Z'
        MenuLine:
        MenuItem: text='~C~lose', command=CloseWindow
            tooltip: "Close this window"
```

Nu sunt permise în antet: `id=`, `on_*=` și blocurile (`style`, `keys`, `anchors`, `when`). Blocul rădăcină nu are
formă inline.

## `style:`

Un bloc `style:` pe orice widget este un set de declarații de foaie de stil doar pentru acel widget. Este verificat
la build; `$variables` sunt rezolvate când rulează programul. Vedeți [Foi de stil](06-stylesheets.md).

```nml
from navml.widgets.dialog.static_text import StaticText

Footer:
    style:
        bg: $dialog-bg

    StaticText:
        width: parent.width
        text: "Ready"
        style:
            fg: yellow
            bold: true
```

## `keys:`

Doar pe rădăcină: tabelul de taste al componentei, de la specificația tastei la comandă.

```nml
from navml.commands import CloseWindow, ZoomWindow
from navml.widgets.window import Window

LogWindow(Window):
    keys:
        escape: CloseWindow
        f5: ZoomWindow
        ctrl+k z: ZoomWindow
```

`ctrl+k z` este o combinație în doi pași (chord): două taste una după alta. Vedeți
[Evenimente, comenzi și taste](05-events-commands-keys.md).

## `commands:`

Doar pe rădăcină: comenzile pe care le tratează această componentă, câte o instrucțiune fiecare. Liniile `enabled:`
și `checked:` de sub o comandă spun când poate rula și dacă un meniu o bifează.

```nml
from navml.commands import ZoomWindow
from navml.widgets.dialog.commands import Clear
from navml.widgets.dialog.input_line import InputLine
from navml.widgets.window import Window

EditorWindow(Window):
    commands:
        ZoomWindow: root.toggle_zoom()
            checked: root.zoomed
        Clear: root.entry.value = ""
            enabled: root.entry.value != ""

    InputLine:
        id: entry
        x: 1
        y: 1
        width: max(0, parent.width - 2)
```

Fiecare linie se compilează în metoda căreia i se livrează comanda (`on_zoom_window`, `on_clear`). Un handler care
are nevoie de mai multe instrucțiuni sau care trebuie să refuze comanda rămâne în Python.

## `anchors:`

Unde stă un widget, spus prin margini. Build-ul le transformă în legări `x`/`y`/`width`/`height`.

```nml
from navml.widgets.dialog.button import Button
from navml.widgets.dialog.list_viewer import ListViewer
from navml.widgets.dialog.static_text import StaticText

Picker:
    StaticText:
        id: heading
        anchors:
            left: 1
            right: 1
            top: 0
        text: "Pick one"

    ListViewer:
        id: list
        anchors:
            left: 1
            right: 1
            below: heading + 1
            bottom: 3

    Button:
        id: ok
        width: 11
        height: 2
        anchors:
            center: horizontal
            bottom: 0
        text: "O~K~"
```

| Cheie | Înseamnă |
|---|---|
| `left`, `top` | distanța de la marginea de început a părintelui |
| `right`, `bottom` | distanța de la marginea de sfârșit a părintelui; singură, widgetul își păstrează dimensiunea |
| `after: id + gap`, `below: id + gap` | atât de departe dincolo de marginea de sfârșit a unui frate |
| `before: id + gap`, `above: id + gap` | atât de departe înainte de marginea de început a unui frate |
| un început și un sfârșit pe aceeași axă | întindere între ele |
| `fill: N` | toate cele patru distanțe |
| `center: horizontal`, `vertical`, `both` | centrat în părinte |

O latură ancorată nu poate fi scrisă și ca linie de proprietate. Copiii unei aranjări (layout) sunt așezați de
aranjare și nu primesc ancore.

## Blocuri `when`

`when CONDITION:` conține linii de proprietate (și cel mult un bloc `anchors:`) care le înlocuiesc pe cele proprii ale
widgetului cât timp condiția este adevărată. Fiecare linie pe care o înlocuiește trebuie scrisă și în afara lui.

```nml
from navml.widgets.dialog.label import Label
from navml.widgets.dialog.radio_buttons import RadioButtons

Choice:
    Label:
        x: 2
        y: 1
        width: 14
        when parent.width < 60:
            y: 2
        text: "~M~ode"
        link: mode

    RadioButtons:
        id: mode
        x: 18
        y: 1
        width: max(0, parent.width - 20)
        height: 1
        when parent.width < 60:
            x: 2
            y: 3
            width: max(0, parent.width - 4)
            height: 2
        items: ["~F~ast", "~S~afe"]
```

Mai multe blocuri `when`: câștigă primul a cărui condiție este adevărată.

## Nume rezervate

- `self`, `root`, `parent` și `event` au un înțeles în fiecare expresie; niciun id, nicio proprietate și niciun import
  nu le poate lua.
- `when` este un cuvânt-cheie; nicio proprietate și niciun id nu se poate numi așa.
- Tot ce scrie generatorul pentru sine începe cu `_`, așa că orice alt nume este liber.

## Etichetele sunt traduse

Un literal șir dat lui `text`, `title`, `label_text`, `items` sau `prompt` este tradus automat și urmează schimbarea
limbii. Șirurile altor proprietăți (`key:`, `history_id:`) sunt nume și rămân așa cum sunt scrise. Vedeți
[Traducerea și textul de la dreapta la stânga](13-i18n.md).
