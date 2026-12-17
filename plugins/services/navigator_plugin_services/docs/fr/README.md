# Services

*Utilitaires > Plugins > Services* liste les services du système et les contrôle, par systemd, OpenRC, runit ou SysVinit.

![La fenêtre Services : sept unités avec leur état et le fait qu'elles démarrent ou non avec le système](shots/services.svg)

| Touche | Effet |
|---|---|
| `Enter` | Afficher les détails d'un service |
| `F3` | Afficher son journal, et le suivre |
| `F4` | Modifier sa configuration |
| `F5`, `F6`, `F7` | Démarrer, redémarrer, recharger |
| `F8`, `Del` | Arrêter, après confirmation |
| `Ctrl+E`, `Ctrl+D` | Activer et désactiver le démarrage avec le système |
| `Ctrl+U` | Afficher vos propres services |
| `Ctrl+A` | Afficher les unités de tous types |
| `Ctrl+S` | Filtrer la liste |
| `Ctrl+R` | Relire la liste |

Modifier un service du système exige généralement root, ce qui vous est proposé.
