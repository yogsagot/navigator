# La calculatrice

`Ctrl+F6`, ou *Utilitaires > Calculatrice*, ouvre la calculatrice. Vous tapez une expression sur la ligne, et sa
valeur est calculée au fur et à mesure de la frappe. `Enter` l'évalue : l'expression entre dans l'historique de la
ligne et la valeur reste sélectionnée, si bien qu'un chiffre commence un nouveau calcul et qu'un opérateur poursuit
à partir de la valeur.

![La face Simple de la calculatrice, avec une expression sur sa ligne et la valeur en dessous](shots/calculator.svg)

## Les quatre faces

La calculatrice a quatre faces, choisies depuis la bande en haut, depuis le menu *Calculatrice*, ou en appuyant de
nouveau sur `Ctrl+F6` pour passer à la suivante. Elle se souvient de la dernière face utilisée.

- *Simple* est une calculatrice de poche : les chiffres et les quatre opérations.
- *Classique* affiche la valeur sous cinq formes à la fois : décimale, hexadécimale, binaire, octale et notation
  scientifique.
- *Scientifique* ajoute des fonctions, un choix d'unité d'angle, une mémoire et la dernière réponse.
- *Programmeur* travaille sur des nombres entiers d'une taille choisie, dans quatre bases.

Dans *Simple*, *Scientifique* et *Programmeur*, un pavé de touches sous la ligne tape dedans, comme le fait le
clavier. Une touche de fonction enveloppe le nombre avant le curseur : `9` puis `√` donne `SQRT(9)`.

## Expressions

| Vous écrivez | Ce que c'est |
|---|---|
| `12`, `1.5`, `.5`, `1E+3` | Des nombres |
| `$FF`, `0FFh`, `0x1F` | Des nombres hexadécimaux |
| `101b`, `0b101` | Des nombres binaires |
| `17o` | Un nombre octal |
| `+`, `-`, `*`, `/` | Les quatre opérations |
| `^` | Une puissance : `2^10` |
| `%` | Le reste de la division de deux nombres entiers |
| `&`, `\|`, `\`, `~` | Et, ou, ou exclusif et non bit à bit |
| `<<`, `>>` | Décalages |
| `=`, `<>`, `<`, `>`, `<=`, `>=` | Comparaisons, qui donnent 1 ou 0 |
| `&&`, `\|\|` | Et, ou de deux valeurs de vérité |
| `(`, `)` | Parenthèses |
| `PI` | Le nombre π |

Majuscules et minuscules sont équivalentes. La multiplication et la division passent avant l'addition et la
soustraction, et une puissance avant toutes.

Les fonctions sont `SIN`, `COS`, `TAN`, `CTAN`, `ARCTAN`, `SQR` (le carré), `SQRT` (la racine carrée), `LN`, `LG`
(le logarithme en base dix), `EXP`, `SIGN`, et `IF(condition, a, b)`, qui vaut `a` quand la condition est vraie et
`b` sinon.

## Classique

![La face Classique : l'expression 2*(3+4) et sa valeur 14 en décimal, hexadécimal, binaire, octal et forme exponentielle, avec Copier en qui choisit laquelle est copiée](shots/calculator-classic.svg)

Les cinq lignes montrent la valeur sous chaque forme ; un nombre non entier montre sa partie entière en
hexadécimal, binaire et octal.

- *Évaluer* calcule l'expression, comme le fait `Enter`.
- *Copier en* choisit la forme, et *Copier* place la valeur dans le presse-papiers sous cette forme.
- *Fermer* ferme la calculatrice.

## Scientifique

![La face Scientifique : sqrt(2)*sin(45) calculé en degrés et valant 1, avec Deg, Rad et Grad et le pavé des fonctions](shots/calculator-scientific.svg)

- *Deg*, *Rad* et *Grad* choisissent l'unité que prennent et rendent les fonctions trigonométriques.
- D'autres fonctions : `ASIN`, `ACOS`, `ATAN`, `SINH`, `COSH`, `TANH`, `ABS`, `CBRT`, `ROOT(x, n)`, `LOG`, `LOG2`,
  `FACT`, et `!` après un nombre pour sa factorielle. `E` est le nombre e.
- `ANS`, ou la touche *Ans*, est la dernière valeur évaluée.
- Les touches de mémoire : *MS* enregistre la valeur, *MR* la rappelle, *M+* et *M−* y ajoutent et en
  soustraient, et *MC* l'efface.
- *2nd* et *hyp* changent ce que tapent les touches de fonction : les fonctions réciproques, et les fonctions
  hyperboliques.

## Programmeur

![La face Programmeur : 255*3+1 affiché sous la forme 2FE, 766, 1 376 et 10 1111 1110 dans les quatre bases, la taille du mot, Signé, et le pavé des chiffres hexadécimaux et des opérations sur les bits](shots/calculator-programming.svg)

- *HEX*, *DEC*, *OCT* et *BIN* choisissent la base dans laquelle vous tapez les nombres. La valeur est affichée
  dans les quatre.
- *QWORD*, *DWORD*, *WORD* et *BYTE* choisissent la taille du nombre : 64, 32, 16 ou 8 bits. Un résultat qui ne
  tient pas est tronqué à cette taille.
- *Signé* lit le nombre comme signé. Décoché, il n'est jamais négatif.
- La division donne un nombre entier.
- Les opérations peuvent aussi s'écrire en mots : `AND`, `OR`, `XOR`, `NAND`, `NOR`, `NOT`, `MOD`, `SHL`, `SHR`,
  `SAR`, `ROL` et `ROR`.
- *Clavier de bits*, dans le menu *Calculatrice*, affiche les 64 bits à la place des touches. Un clic ou `Space`
  inverse un bit.

## Touches

| Touche | Ce qu'elle fait |
|---|---|
| `Enter` | Évaluer |
| `Ctrl+F6` | La face suivante |
| `Ctrl+1` à `Ctrl+4` | Simple, Classique, Scientifique, Programmeur, là où le terminal envoie ces touches |
| `Down` sur la ligne | L'historique des expressions |
| `Esc` | Fermer la calculatrice |
