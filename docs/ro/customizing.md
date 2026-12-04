# Taste și culori

## Atribuirea tastelor

*Opțiuni > Configurare > Atribuire taste* schimbă ce face fiecare tastă. Tastele sunt listate pe secțiuni, câte una
pentru fiecare loc în care funcționează: peste tot, managerul de fișiere, editorul, vizualizatorul, casetele de
dialog și așa mai departe.

![Caseta Atribuire taste: secțiunile în stânga, comenzile uneia dintre ele cu tastele lor și butoanele în dreapta](shots/key-bindings.svg)

Alegeți o comandă și apăsați tasta pe care o doriți pentru ea.

*Salvare* scrie întregul set într-un fișier, iar *Încărcare* citește unul. Navigator vine cu patru seturi: cel
implicit și seturi după WordStar, DOS Navigator 1.51 și Emacs.

Atribuirile sunt păstrate în `keybindings.ini` din directorul de configurare. Tastele care mută cursorul în liste și
în text sunt fixe.

## Culori

*Opțiuni > Culori* schimbă culorile temei folosite.

![Caseta Culori: grupul Panou de fișiere ales, elementele lui, culorile de prim-plan și de fundal, atributele și un eșantion de text](shots/colors.svg)

- *Grup* și *Element* aleg ce se colorează.
- *Prim-plan* și *Fundal* aleg dintre cele șaisprezece culori; liniile de lângă ele primesc orice culoare, ca nume
  sau ca `#rrggbb`.
- Cele cinci casete stabilesc aldin, estompat, cursiv, subliniat și invers. O casetă care afișează `?` lasă
  atributul așa cum îl moștenește elementul.

Ecranul urmează modificările pe măsură ce le faceți. *OK* păstrează modificările pentru această temă; *Anulare*
readuce totul cum era.

*Stocare paletă* salvează culorile ca temă proprie, pe care apoi `--theme` și *Încărcare paletă* o găsesc.
*Încărcare paletă* preia culorile unei alte teme.

Pentru a folosi o altă temă, porniți Navigator cu `--theme NAME`; `--list-themes` le numește.
