# Assistent

El connector assistant demana a Claude, el model d'IA d'Anthropic, que expliqui fitxers, que escrigui una ordre de
l'intèrpret per al que descriviu i que escrigui missatges de commit. Només envia alguna cosa quan trieu una de les
seves ordres, i abans de la primera petició d'una sessió diu què envia.

Necessiteu una clau de l'API d'Anthropic, de la Claude Console (`console.anthropic.com`). Establiu-la a
`Opcions > Configuració general > Assistent` amb *Clau de l'API...*, o a la variable d'entorn `ANTHROPIC_API_KEY`. Si
l'eina de línia d'ordres d'Anthropic té la sessió iniciada (`ant auth login`), es fa servir quan no hi ha cap clau
establerta. Les peticions es facturen al compte de la clau.

## Ordres

| Ordre | On | Què fa |
|---|---|---|
| *Explica aquest fitxer* | `Utilitats > Connectors > Assistent`, el menú contextual d'un fitxer (sota *Connectors*) | Envia el fitxer sota el cursor i obre l'explicació de Claude al visualitzador: què és el fitxer, com està fet, què hi destaca |
| *Resumeix aquest fitxer* | El mateix | L'essència del fitxer en unes quantes frases i els seus punts principals |
| *Ordre a partir d'una descripció...* | `Utilitats > Connectors > Assistent` | Pregunta què ha de fer l'ordre i posa l'ordre que escriu Claude a la línia d'ordres, amb una nota que diu què fa. **No s'executa**: llegiu-la, canvieu-la si cal i premeu `Enter` vosaltres mateixos |
| *Suggereix un missatge (Assistent)...* | La finestra de commit del connector git, menú `Git` | Envia el que està preparat (`git diff --cached`) i posa el missatge que escriu Claude a la línia del missatge. Editeu-lo abans de fer el commit |

Les respostes d'*Explica* i *Resumeix* són pàgines Markdown, desades al directori de memòria cau de Navigator, de manera
que les podeu tornar a obrir des d'`Historial de visualització`.

## Què s'envia

- *Explica* i *Resumeix*: el nom del fitxer i el seu text. Per a un fitxer més gran que el límit de la configuració
  (256 KiB al principi) es pregunta: podeu enviar-ne la primera part o res. Els fitxers binaris no s'envien.
- *Ordre a partir d'una descripció*: el que heu escrit, el camí del directori del plafó actiu, el nom del vostre
  intèrpret d'ordres i del vostre sistema operatiu. Cap nom de fitxer i cap contingut de fitxer.
- *Suggereix un missatge*: els canvis preparats, fins al mateix límit.

La primera petició de cada sessió de Navigator pregunta abans d'enviar, i diu què s'envia i el model. No s'envia res
quan Navigator s'inicia, quan es llista un directori ni quan visualitzeu un fitxer.

Quan el model es nega a respondre, se us diu. Amb Opus i Sonnet, la petició porta la reserva del costat del servidor
d'Anthropic: si un model es nega per motius de seguretat, en respon un altre que tria Anthropic, dins de la mateixa
petició.

## Configuració

`Opcions > Configuració general > Assistent`:

| Opció | Què fa |
|---|---|
| *Model* | Claude Opus 5.5 (el més capaç, al principi), Sonnet 5.5 (més ràpid, a meitat de preu) o Haiku 5.5 (el més ràpid i barat) |
| *Esforç* | Quant pensa el model abans de respondre. *Mitjà* al principi; *Alt* és més lent i costa més, *Baix* és més ràpid |
| *Màxim enviat d'un fitxer* | El límit en KiB per sobre del qual es pregunta per un fitxer |
| *Pregunta abans de la primera petició d'una sessió* | Desactivada, no es pregunta res tret que un fitxer sigui massa gran |
| *Clau de l'API...* | Estableix la clau, desada a l'anell de claus de l'escriptori quan *Desa a l'anell de claus* està marcada, si no a `navigator.ini` com a text pla. Una clau buida l'elimina. La línia del costat diu d'on ve la clau en ús |
