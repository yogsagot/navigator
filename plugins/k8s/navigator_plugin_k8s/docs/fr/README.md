# Kubernetes

Le plugin Kubernetes ouvre dans un panneau les fichiers des conteneurs de vos pods, comme Navigator ouvre ceux d'un conteneur Docker : vous pouvez les parcourir, les afficher et les modifier, et copier des fichiers vers l'intérieur et vers l'extérieur avec `F5`. Il ouvre aussi un shell dans un conteneur. Il lance `kubectl` à chaque étape, `kubectl` doit donc être installé et configuré pour votre cluster (`kubectl get pods` fonctionne).

## Ouvrir un pod

`Utilitaires > Connexion > Pod Kubernetes...` (ou *Pod Kubernetes...* sous *Lien* dans la boîte `Alt+F1`/`Alt+F2`) ouvre un gestionnaire de connexions. Sous vos connexions enregistrées, il liste chaque conteneur en cours d'exécution dans les pods du contexte courant, sous la forme `namespace/pod/container` ; choisissez-en un et appuyez sur *Connecter*. `Ctrl+R` relit la liste. *Nouveau* conserve celui qui est choisi comme connexion enregistrée.

Depuis la ligne de commande : `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, ou `nav k8s:///default/` pour l'espace de noms `default` du contexte courant.

## Ce qui est affiché

Les trois premiers niveaux sont ceux du cluster :

| Où | Ce qui est listé |
|---|---|
| La racine | Les espaces de noms du contexte |
| Un espace de noms | Ses pods, chacun avec l'heure à laquelle il a démarré. Un pod qui n'est pas en cours d'exécution est listé, et y entrer indique pourquoi |
| Un pod | Ses conteneurs |
| Un conteneur | Ses fichiers, à partir de `/` |

Dans un conteneur, tout fonctionne comme dans un conteneur Docker : l'affichage, la modification, la copie vers l'intérieur et vers l'extérieur, la création de répertoires, le renommage, la suppression, les attributs, les liens. Les espaces de noms, les pods et les conteneurs eux-mêmes ne peuvent pas être modifiés d'ici, et un fichier ne peut pas être déplacé d'un conteneur à un autre en une seule étape (il est copié, puis l'original est supprimé).

Un conteneur a besoin d'un shell (`sh`) et des outils habituels (`ls`, `stat`, `cat`) pour que ses fichiers puissent être lus. Un conteneur distroless (sans distribution, avec la seule application) n'en a aucun, ce que Navigator signale.

## Un shell dans un conteneur

`Utilitaires > Shell distant > Pod Kubernetes...` choisit un conteneur dans le même gestionnaire de connexions et y ouvre un shell (`kubectl exec -it`), dans le répertoire choisi, avec `bash` quand le conteneur l'a. La fenêtre se ferme quand vous quittez le shell ; elle reste ouverte quand `kubectl` lui-même a échoué, afin que vous puissiez lire pourquoi.

## Contextes

Le contexte est l'hôte de l'adresse : `k8s://prod/...` utilise le contexte `prod` de `kubectl`, et un hôte vide (`k8s:///...`) le contexte courant. Un nom de contexte contenant des deux-points ou des barres obliques, comme celui d'un cluster EKS, s'écrit encodé dans l'adresse.
