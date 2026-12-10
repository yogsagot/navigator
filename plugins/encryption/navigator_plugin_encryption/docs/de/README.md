# Verschlüsselung

*Datei > Kodierung > Verschlüsselung* verschlüsselt und entschlüsselt Dateien mit GnuPG (`gpg`) oder `age`. Ein
Programm, das nicht installiert ist, ist ausgegraut.

![Der Dialog Dateien verschlüsseln: das Programm, eine Passphrase oder die Schlüssel der Empfänger, und zwei Optionen](shots/encryption.svg)

*Verschlüsseln* wirkt auf die markierten Dateien und auf alles in einem markierten Verzeichnis. Jede Datei wird neben
sich als `NAME.gpg` oder `NAME.age` geschrieben.

- *Programm* ist *GnuPG (gpg)* oder *age*.
- *Verschl. für* eine *Passphrase*, die zweimal eingegeben wird, oder für *Schlüssel der Empfänger*. Empfänger werden
  durch Leerzeichen getrennt: Schlüssel-IDs oder Fingerabdrücke für gpg, Schlüssel oder Schlüsseldateien für age.
  *Schlüssel* wählt aus den Schlüsseln von gpg.
- *ASCII-Armor* schreibt die verschlüsselten Dateien als Text; gpg nennt sie `NAME.asc`.
- *Originale löschen* entfernt jede Datei, sobald ihre verschlüsselte Kopie geschrieben ist.

*Entschlüsseln* wirkt auf die markierten verschlüsselten Dateien oder die unter dem Cursor und schreibt jede neben
sich zurück, unter ihrem Namen ohne die Endung. Nach einer Passphrase wird nur gefragt, wenn eine Datei eine
braucht, und dann einmal für alle.
