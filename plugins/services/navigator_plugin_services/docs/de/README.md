# Dienste

*Extras > Plugins > Dienste* listet die Dienste des Systems auf und steuert sie, über systemd, OpenRC, runit oder SysVinit.

![Das Fenster Dienste: sieben Units mit ihrem Zustand und ob sie beim Booten starten](shots/services.svg)

| Taste | Wirkung |
|---|---|
| `Enter` | Die Einzelheiten eines Dienstes zeigen |
| `F3` | Sein Protokoll zeigen und ihm folgen |
| `F4` | Seine Konfiguration bearbeiten |
| `F5`, `F6`, `F7` | Starten, neu starten, neu laden |
| `F8`, `Del` | Nach Rückfrage stoppen |
| `Ctrl+E`, `Ctrl+D` | Den Start beim Booten aktivieren und deaktivieren |
| `Ctrl+U` | Ihre eigenen Dienste zeigen |
| `Ctrl+A` | Units jedes Typs zeigen |
| `Ctrl+S` | Die Liste filtern |
| `Ctrl+R` | Die Liste neu einlesen |

Das Ändern eines Systemdienstes braucht meist root, was Ihnen angeboten wird.
