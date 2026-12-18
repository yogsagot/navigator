# Courrier

Le plugin mail ouvre les fichiers de courrier comme Navigator ouvre un zip : `Enter` sur un `.eml` (un message) ou un `.mbox` (une boîte aux lettres de plusieurs messages) y entre. Consultez ce qu'il contient avec `F3`, et copiez les pièces jointes vers l'autre panneau avec `F5`. Rien à l'intérieur ne peut être modifié.

## Ce qu'il contient

Un `.mbox` contient un répertoire par message, numéroté dans l'ordre où les messages figurent dans le fichier, avec la date et l'objet : `12 2026-12-01 Facture de novembre`. Un `.eml` contient directement les mêmes fichiers.

| Fichier | Ce que c'est |
|---|---|
| `message.txt` | L'expéditeur et le destinataire, la date et l'objet, puis le texte du message |
| `message.html` | La version HTML du message, s'il en a une (`F3` l'affiche mise en page) |
| `message.eml` | Le message tel qu'il est dans le fichier, en-têtes compris |
| Chaque pièce jointe | Sous son propre nom. Deux pièces jointes de même nom sont numérotées (`data (2).csv`) ; une pièce jointe sans nom s'appelle `attachment-N` |
| Un message transféré | Sous la forme `Subject.eml`, où `Enter` entre à son tour |

## Autres fichiers de courrier

Un fichier de courrier sans l'une de ces extensions (la boîte `Inbox` de Thunderbird, un fichier isolé d'un Maildir) s'ouvre avec `Ctrl+PgDn` (`Fichier > Archive > Ouvrir l'archive`) sur ce fichier.

Une grande boîte aux lettres est lue une seule fois à l'ouverture, sous une fenêtre de progression que `Esc` interrompt.

## Réglages

`[plugin_mail] enter_opens_mail` dans `navigator.ini` (activé au départ) : désactivé, `Enter` sur un `.eml` ou un `.mbox` l'ouvre comme tout autre fichier, dans votre logiciel de messagerie ; `Ctrl+PgDn` y entre toujours. Le changement prend effet au prochain démarrage.
