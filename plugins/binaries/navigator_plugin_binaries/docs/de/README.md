# Binärdateien

Das Plugin binaries zeigt, was eine ausführbare Datei oder eine Bibliothek ist. `F3` auf einer solchen Datei öffnet sie
als Baum, so wie `F3` die Daten einer JSON-Datei zeigt: Einen Zweig öffnen Sie mit `Enter` oder `Right`, suchen mit
`F7`, einen Wert kopieren Sie mit `Ctrl+Shift+C`. `Shift+F3` wechselt zu den Bytes der Datei, und `Alt+F3` zeigt von
vornherein die Bytes.

Eine Datei wird an ihren ersten Bytes erkannt, nicht an ihrem Namen, daher öffnet sich auch ein Programm ohne Endung:

| Art | Woher sie stammt |
|---|---|
| ELF | Linux, die BSDs und die meisten anderen Unix-Systeme: Programme, `.so`-Bibliotheken, `.o`-Objekte, Kernelmodule |
| PE | Windows und EFI: `.exe`, `.dll`, `.sys`, `.efi` |
| Mach-O | macOS und iOS, auch Universal-Dateien, die mehrere Architekturen enthalten |

## Was der Baum enthält

- **Datei**: der Pfad, die Größe und die Art.
- **Kopf**: 32 oder 64 Bit, die Byte-Reihenfolge, der Prozessor, der Typ (Programm, Bibliothek, Objekt), der
  Einsprungpunkt. Bei ELF auch der Programminterpreter (der dynamische Linker).
- **Programmköpfe**, **Sektionen** (ELF, PE), **Ladebefehle** und **Segmente** (Mach-O): wo jeder Teil in der Datei
  und im Speicher liegt.
- **Dynamisch** (ELF): die Bibliotheken, die sie braucht, ihr eigener soname und ihre Laufzeitpfade.
- **Benötigte Bibliotheken**: jede Bibliothek, die sie lädt, und wo sie auf diesem Rechner gefunden würde, oder *nicht
  gefunden*. Bei ELF ist das genau das, was der dynamische Linker täte: die Laufzeitpfade, `LD_LIBRARY_PATH`,
  `/etc/ld.so.cache` und die Standardverzeichnisse, wobei nur eine Bibliothek für denselben Prozessor und dieselbe
  Bitbreite genommen wird. **Alle geladenen Bibliotheken** folgt auch dem, was die Bibliotheken selbst brauchen, wie
  `ldd` es tut, ohne etwas auszuführen. Bei einer Windows-Datei wird nur in ihrem eigenen Verzeichnis gesucht.
- **Symbole**, **Dynamische Symbole** (ELF, Mach-O), **Importe** und **Exporte** (PE): jeder Name, seine Art und seine
  Adresse, oder *undefiniert*, wenn eine andere Bibliothek ihn bereitstellt.
- **Zeichenketten**: die Folgen lesbaren Textes in der Datei, wie `strings` sie findet, jede unter ihrem Offset.
- **Probleme**: was nicht gelesen werden konnte, wenn die Datei beschädigt oder abgeschnitten ist. Was gelesen werden
  konnte, wird trotzdem gezeigt.

Eine große Datei wird unter einem Dialog *Datei wird gelesen* gelesen, den `Esc` abbricht. Nur Dateien auf der
Festplatte werden so gelesen; auf einem anderen Laufwerk zeigt `F3` die Bytes.

Das Kontextmenü eines Panels hat (unter *Plugins*) auf einer ausführbaren Datei oder einer Bibliothek den Eintrag
*Binärinformationen*, der den Baum auch dann öffnet, wenn `F3` auf die Bytes eingestellt ist.

## Einstellungen

`Optionen > Einstellungen > Binärdateien`:

| Einstellung | Was sie bewirkt |
|---|---|
| *F3 öffnet die Informationen einer ausführbaren Datei* | Ausgeschaltet zeigt `F3` die Bytes einer Binärdatei wie bei jeder anderen Datei; das Kontextmenü (unter *Plugins*) öffnet den Baum weiterhin |
| *Kürzeste Zeichenkette* | Die kleinste Zahl aufeinanderfolgender Zeichen, die als Zeichenkette zählt (anfangs 6) |
| *Maximal gelistete Zeichenketten* | Die größte Zahl von Zeichenketten, die der Baum enthält (anfangs 50000); 0 listet keine und liest schneller |
