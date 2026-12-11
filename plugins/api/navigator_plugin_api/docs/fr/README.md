# Client API

![Une requête dans le client API : la méthode et l'URL, l'environnement, les pages de la requête et le JSON reçu en retour](shots/api-request.svg)

Le client API envoie des requêtes HTTP et affiche ce qui revient, comme le font Postman et Bruno. Il conserve les
requêtes à la manière de Bruno : une **collection** est un dossier contenant un fichier `bruno.json`, et chaque
requête y est un fichier texte `.bru` ; une collection se parcourt donc dans un panneau, se garde dans git et
s'ouvre aussi dans Bruno.

`Enter` sur un fichier `.bru` ouvre la requête dans sa fenêtre. *Utilitaires > Plugins > Client API* propose le
reste :

| Entrée | Action |
|---|---|
| *Nouvelle requête...* | Une requête dans le répertoire du panneau, nommée dans une boîte. Un répertoire qui n'appartient à aucune collection en devient une |
| *Importer cURL...* | Une commande `curl`, collée, ouverte comme nouvelle requête |
| *Importer Postman...* | Une collection Postman (v2.1) transformée en collection dans un nouveau dossier du répertoire du panneau |
| *Importer OpenAPI...* | Un document OpenAPI 3 (JSON ou YAML) transformé en collection : une requête par opération, un dossier par tag, un environnement par serveur |
| *Environnements...* | Les environnements de la collection où se trouve le panneau |
| *Historique...* | Ce qui a été envoyé, le plus récent d'abord |

## La fenêtre de requête

La ligne du haut contient la méthode, l'URL et *Envoyer* ; la ligne en dessous, l'**environnement** d'où sont
remplies les `{{variables}}` de la requête. En dessous se trouvent les pages de la requête :

- *Paramètres* : la chaîne de requête (query). Elle suit l'URL, et l'URL la suit.
- *En-têtes* : les en-têtes propres à la requête. Ceux de ses dossiers et de la collection (`folder.bru`,
  `collection.bru`) sont ajoutés à l'envoi, ceux de la requête l'emportant.
- *Corps* : son type -- aucun, JSON, texte, XML, formulaire encodé en URL ou formulaire multipart -- et son texte,
  dans l'éditeur, ou ses champs. Un champ multipart dont la valeur est `@file(path)` envoie ce fichier.
- *Auth* : aucune, *inherit* (celle du dossier ou de la collection), Basic, Bearer, une clé d'API dans un en-tête
  ou dans la query, ou les client credentials OAuth2, dont le jeton est obtenu une fois et gardé jusqu'à son
  expiration.
- *Variables* : les variables propres à la requête.

Sur une page de lignes, `Ins` en ajoute une, `Enter` la modifie, `Del` la supprime et `Space` la fait passer
d'envoyée à gardée mais non envoyée, comme les boutons à côté de la liste.

Sous les pages se trouve ce qui est revenu : le statut, le temps pris et la taille, puis le corps -- le JSON indenté
et coloré, le Markdown et le HTML montrés comme `F3` les montre -- et les en-têtes. Une variable que rien ne définit
est nommée à côté de l'environnement, et envoyée telle qu'elle est écrite.

| Touche | Action |
|---|---|
| `Ctrl+Enter` | Envoyer la requête. *Requête > Arrêter* l'arrête |
| `F2` | Enregistrer la requête dans son fichier `.bru`. Une requête jamais enregistrée demande un nom |
| `F3` | Le corps de la réponse dans une fenêtre de visualisation |
| `Shift+F3` | Un corps JSON sous forme de l'arbre de données de `F3` |
| `Shift+F2` | Enregistrer le corps de la réponse dans un fichier |

*Requête > Copier en cURL* place la requête dans le presse-papiers sous forme de commande `curl`, ses variables
remplies et son authentification ajoutée. L'enregistrement conserve ce que la fenêtre ne montre pas : une
collection créée dans Bruno garde ses scripts et ses tests, que le client API n'exécute pas.

## Variables et environnements

`{{name}}` dans l'URL, un en-tête, un champ ou le corps est rempli à l'envoi, à partir du premier de ces endroits
qui le définit : les variables propres à la requête, celles de ses dossiers (le plus proche d'abord),
l'environnement choisi, puis celles de la collection elle-même. `{{process.env.NAME}}` lit le fichier `.env` à côté
de `bruno.json`, puis l'environnement de Navigator lui-même.

*Environnements...* liste les environnements de la collection (`environments/NAME.bru`) et les variables de
chacun. Une variable marquée *Secret* garde sa valeur dans le trousseau du bureau, jamais dans le fichier : le
fichier ne fait que la nommer, si bien qu'une collection peut être partagée sans ses mots de passe ni ses jetons.
Sans trousseau, mettez la valeur d'un secret dans le fichier `.env` sous le même nom.

## Historique

Chaque requête envoyée est conservée avec ce qu'elle a reçu en retour. *Historique...* les liste ; le filtre garde
les lignes contenant ce qu'on y tape. `Enter` ouvre une requête telle qu'elle a été envoyée, non enregistrée, sa
réponse affichée ; `F3` affiche la réponse ; `Del` supprime l'entrée. *Effacer l'historique*, sur la page *Démarrage*
de *Options > Réglages*, le vide à chaque démarrage, comme les historiques de Navigator lui-même.

## Dans les panneaux

La colonne *Méthode*, cochée dans *Réglage des colonnes*, affiche la méthode de chaque requête à côté de son nom. Un
clic droit sur un fichier `.bru` propose *Ouvrir dans le client API* et *Copier en cURL*, la requête telle qu'elle
est écrite.

## Réglages

*Options > Réglages > Client API* contient le délai d'attente, le suivi ou non des redirections et la vérification
ou non des certificats, la taille maximale du corps de réponse lu, le nombre de requêtes que garde l'historique, et
si `Enter` sur un fichier `.bru` l'ouvre ici. L'extension a besoin de `httpx` ; sans lui rien n'est envoyé, et la
fenêtre de requête indique quoi installer.
