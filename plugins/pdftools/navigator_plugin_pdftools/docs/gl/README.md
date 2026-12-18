# Ferramentas PDF

As ferramentas PDF traballan cos ficheiros PDF seleccionados no panel: os marcados ou o que está baixo o cursor. Están
en `Utilidades > Complementos > Ferramentas PDF`; *Xirar páxinas* e *Extraer páxinas* tamén están no menú do botón
dereito dun PDF (en *Complementos*).

Cada ficheiro novo vai xunto ao orixinal, no mesmo directorio, e nunca se sobrescribe un ficheiro existente: un nome
que xa está ocupado recibe un número, como en `merged (2).pdf`. A única excepción é *Xirar páxinas* con
*Reemprazar o orixinal*. Un ficheiro escríbese enteiro ou non se escribe, e unha operación longa mostra o seu progreso
e pódese deter.

## Combinar

`Combinar...` pon as páxinas dos PDF seleccionados (dous ou máis) unhas tras outras nun ficheiro novo. O cadro lístaos
na orde en que seguirán as súas páxinas: mova un con *Subir* e *Baixar*, e déalle un nome ao ficheiro novo
(`merged.pdf` ao principio).

## Dividir en páxinas

Cada páxina de cada PDF seleccionado convértese nun ficheiro propio: `report.pdf` dá `report-001.pdf`, `report-002.pdf`
e así sucesivamente.

## Extraer páxinas

Pregunta que páxinas e despois escríbeas, na orde indicada, nun ficheiro novo que leva o seu nome: `report-p1-3,5.pdf`.
As páxinas indícanse como nun diálogo de impresión: `1-3, 5, 8-` son as páxinas 1 a 3, a páxina 5 e da páxina 8 ata o
final; `3,1` pon a páxina 3 antes da páxina 1.

## Xirar páxinas

Pregunta que páxinas (todas ao principio) e en que sentido: 90 graos á dereita, 180 graos ou 90 graos á esquerda. O
resultado vai a `report-rotated.pdf` ou, con *Reemprazar o orixinal*, sobre o propio ficheiro.

## Cifrar e descifrar

`Cifrar...` pide un contrasinal dúas veces e escribe `report-encrypted.pdf`, que pide ese contrasinal ao abrilo. Usa
AES-256 cando está instalado o paquete de Python `cryptography`; sen el úsase o RC4, máis débil, e avísase diso.

`Descifrar...` pide o contrasinal dos PDF cifrados seleccionados e escribe `report-decrypted.pdf` sen el.

Un PDF que precisa contrasinal non se pode combinar, dividir, extraer nin xirar: descífreo primeiro.
