# Als root arbeiten

Wird ein Schritt auf Ihrer Festplatte verweigert, weil Ihnen die Berechtigung fehlt, kann Navigator ihn als root
wiederholen. Es fragt über `sudo` nach Ihrem Passwort oder lässt `pkexec` fragen. Das Passwort wird nicht
gespeichert, aber der Root-Zugriff bleibt nach seinem letzten Schritt einige Minuten offen und wird geschlossen, wenn
Navigator beendet wird.

## Die Frage Als root

Wird Kopieren, Verschieben, Löschen, Umbenennen, das Erstellen eines Verzeichnisses oder einer Verknüpfung, das
Ändern von Attributen, das Speichern im Editor oder das Lesen einer Datei verweigert, bietet die Meldung *Als root*
an: neben *Übergehen* und *Abbrechen*, wenn es mit weiteren Dateien weitergehen kann, wie beim Kopieren oder Löschen,
und sonst neben *Abbrechen* allein. Wählen Sie es und geben Sie Ihr Passwort ein, wird der Schritt als root
wiederholt -- und ebenso jeder spätere Schritt derselben Operation, ohne erneute Frage.

Wenn Sie in ein Verzeichnis wechseln, das Sie nicht lesen dürfen, wird dieselbe Frage gestellt. Wird sie beantwortet,
listet das Panel das Verzeichnis als root auf: Sein Pfad wird als `root:///path` angezeigt, und Kopieren, Löschen,
Ansehen, Bearbeiten und alles Übrige funktionieren dort wie überall. Befehle, die als Sie statt als root liefen, etwa
*Ins Panel* und *Harte Links zeigen*, sind dort ausgegraut. Der Wechsel nach oben in ein Verzeichnis, das Sie lesen
dürfen, bringt das Panel zurück auf die Festplatte.

## Root-Zugriff

*Extras > Root-Zugriff erlangen* fragt einmal nach dem Passwort und hält den Root-Zugriff offen: Bis er geschlossen
wird, öffnet sich ein Verzeichnis, das Sie nicht lesen dürfen, ohne Rückfrage als root, und die
[Konsole](console.md) führt eine Root-Shell aus, die dem Panel folgt. Solange er offen ist, wird *ROOT* in der
Menüleiste neben der Uhr angezeigt und in der Tastenleiste, wenn die Menüleiste ausgeblendet ist oder die Konsole
angezeigt wird.

*Extras > Root-Zugriff schließen* -- derselbe Eintrag, umbenannt, solange der Root-Zugriff offen ist -- oder ein Klick
auf *ROOT* schließt ihn: Die Panels, die als root unterwegs waren, kehren auf die Festplatte zurück, und die Konsole
kehrt zu Ihrer eigenen Shell zurück.

Der Root-Zugriff schließt sich auch von selbst, wenn er eine Weile nicht verwendet wurde, und immer, wenn Navigator
beendet wird.

## Einstellungen

Auf der Seite [System](settings.md#system) der Einstellungen:

- *Root-Zugriff* wählt, wie root erlangt wird: *Auto* verwendet `sudo`, sonst `pkexec`; *sudo* und *pkexec*
  verwenden das jeweilige Programm; *Nie anbieten* schaltet es ab. Mit *Nie anbieten* oder wenn keines der beiden
  Programme installiert ist, bietet nichts *Als root* an.
- *Root offen halten* gibt an, wie viele Minuten der Root-Zugriff nach seinem letzten Schritt offen bleibt. Bei `0`
  schließt er sich, sobald jede Operation endet.

Läuft Navigator bereits als root, wird nichts angeboten: Jeder Schritt ist dann der von root.
