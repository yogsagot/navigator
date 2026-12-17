# Assistant

Le plugin assistant demande à Claude, le modèle d'IA d'Anthropic, d'expliquer des fichiers, d'écrire une commande shell pour ce que vous décrivez et de rédiger des messages de commit. Il n'envoie quelque chose que lorsque vous choisissez l'une de ses commandes, et il indique ce qu'il envoie avant la première requête d'une session.

Il vous faut une clé d'API Anthropic, obtenue dans la Claude Console (`console.anthropic.com`). Définissez-la dans `Options > Réglages > Assistant` avec *Clé d'API...*, ou dans la variable d'environnement `ANTHROPIC_API_KEY`. Si l'outil en ligne de commande d'Anthropic est connecté (`ant auth login`), il est utilisé lorsqu'aucune clé n'est définie. Les requêtes sont facturées au compte de la clé.

## Commandes

| Commande | Où | Ce qu'elle fait |
|---|---|---|
| *Expliquer ce fichier* | `Utilitaires > Plugins > Assistant`, le menu contextuel (clic droit) d'un fichier (sous *Plugins*) | Envoie le fichier sous le curseur et ouvre l'explication de Claude dans la visionneuse : ce qu'est le fichier, comment il est construit, ce qui s'y distingue |
| *Résumer ce fichier* | Les mêmes | L'essentiel du fichier en quelques phrases et ses points principaux |
| *Commande d'après une description...* | `Utilitaires > Plugins > Assistant` | Demande ce que la commande doit faire, et place la commande écrite par Claude sur la ligne de commande, avec une note qui dit ce qu'elle fait. **Elle n'est pas exécutée** : lisez-la, modifiez-la si besoin, et appuyez vous-même sur `Enter` |
| *Suggérer un message (Assistant)...* | La fenêtre Commit du plugin git, menu `Git` | Envoie ce qui est indexé (`git diff --cached`) et place le message écrit par Claude dans la ligne du message. Modifiez-le avant de faire le commit |

Les réponses à *Expliquer* et *Résumer* sont des pages Markdown, conservées dans le répertoire de cache de Navigator ; vous pouvez donc les rouvrir depuis `Historique de visualisation`.

## Ce qui est envoyé

- *Expliquer* et *Résumer* : le nom du fichier et son texte. Pour un fichier plus grand que la limite fixée dans les réglages (256 KiB au départ), une question est posée : vous pouvez en envoyer la première partie ou rien. Les fichiers binaires ne sont pas envoyés.
- *Commande d'après une description* : ce que vous avez saisi, le chemin du répertoire du panneau actif, le nom de votre shell et celui de votre système d'exploitation. Aucun nom de fichier ni contenu de fichier.
- *Suggérer un message* : les modifications indexées, jusqu'à la même limite.

La première requête de chaque session de Navigator demande confirmation avant l'envoi, en nommant ce qui est envoyé et le modèle. Rien n'est envoyé au démarrage de Navigator, lors du listage d'un répertoire ni lorsque vous visualisez un fichier.

Lorsque le modèle refuse de répondre, vous en êtes informé. Avec Opus et Sonnet, la requête comporte le repli côté serveur d'Anthropic : si un modèle refuse pour des raisons de sécurité, un autre modèle choisi par Anthropic répond à sa place, dans la même requête.

## Réglages

`Options > Réglages > Assistant` :

| Réglage | Ce qu'il fait |
|---|---|
| *Modèle* | Claude Opus 5.5 (le plus capable, par défaut), Sonnet 5.5 (plus rapide, à moitié prix) ou Haiku 5.5 (le plus rapide et le moins cher) |
| *Effort* | La quantité de réflexion du modèle avant de répondre. *Moyen* par défaut ; *Élevé* est plus lent et coûte plus cher, *Faible* est plus rapide |
| *Part maximale d'un fichier envoyée* | La limite au-delà de laquelle une question est posée pour un fichier, en KiB |
| *Demander avant la première requête d'une session* | Désactivé, rien n'est demandé sauf si un fichier est trop grand |
| *Clé d'API...* | Définit la clé, conservée dans le trousseau du bureau lorsque *Enregistrer dans le trousseau* est coché, sinon dans `navigator.ini` en clair. Une clé vide la supprime. La ligne à côté indique d'où vient la clé utilisée |
