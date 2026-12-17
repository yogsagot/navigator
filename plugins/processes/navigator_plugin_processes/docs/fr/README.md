# Liste des processus

*Utilitaires > Plugins > Liste des processus* affiche les processus en cours d'exécution.

![La fenêtre Liste des processus : huit processus avec leur utilisateur, leur état, leur part de processeur, leur mémoire et leur commande](shots/process-list.svg)

| Touche | Effet |
|---|---|
| Saisie, `F4` | Filtrer la liste sur les processus dont la commande, le nom, l'utilisateur ou le numéro contient le texte ; `Esc` l'efface |
| `Ctrl+T` | Afficher les processus sous forme d'arbre de parents et d'enfants |
| `Ctrl+H` | N'afficher que vos propres processus |
| `Ctrl+P`, `Ctrl+U`, `Ctrl+E`, `Ctrl+L`, `Ctrl+Z`, `Ctrl+N` | Trier par numéro, utilisateur, état, charge processeur, mémoire, commande |
| `Left`, `Right` | Faire défiler les commandes longues |
| `F3` | Afficher les détails d'un processus |
| `F7` | Envoyer un signal de votre choix |
| `F8`, `Del` | Terminer le processus, après confirmation |
| `Ctrl+R` | Relire la liste |

Un clic sur le titre d'une colonne trie selon celle-ci. Quand un signal est refusé faute de permission, il vous est
proposé de l'envoyer en tant que root.

## Moniteur système

*Utilitaires > Plugins > Moniteur système* affiche la charge de chaque processeur, la mémoire et le swap utilisés, ainsi que
les températures et les vitesses des ventilateurs que la machine indique.

![La fenêtre Moniteur système : une barre pour chaque processeur, la mémoire et le swap, et deux températures](shots/system-monitor.svg)
