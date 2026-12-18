# Kubernetes

Das Plugin Kubernetes öffnet die Dateien in den Containern Ihrer Pods in einem Panel, so wie Navigator die eines
Docker-Containers öffnet: Sie können sie durchsehen, betrachten und bearbeiten und mit `F5` Dateien hinein- und
herauskopieren. Es öffnet auch eine Shell in einem Container. Für jeden Schritt führt es `kubectl` aus, daher muss
`kubectl` installiert und für Ihren Cluster eingerichtet sein (`kubectl get pods` funktioniert).

## Einen Pod öffnen

`Extras > Verbindung > Kubernetes-Pod...` (oder *Kubernetes-Pod...* unter *Verbindung* in der Liste von
`Alt+F1`/`Alt+F2`) öffnet einen Verbindungsmanager. Unter Ihren gespeicherten Verbindungen listet er jeden laufenden
Container in den Pods des aktuellen Kontexts auf, als `namespace/pod/container`; wählen Sie einen und *Verbinden*.
`Ctrl+R` liest die Liste neu. *Neu* behält den gewählten als gespeicherte Verbindung.

Von der Befehlszeile: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` oder `nav k8s:///default/` für den Namespace
`default` des aktuellen Kontexts.

## Was angezeigt wird

Die ersten drei Ebenen gehören dem Cluster:

| Wo | Was aufgelistet wird |
|---|---|
| Die Wurzel | Die Namespaces des Kontexts |
| Ein Namespace | Seine Pods, jeder mit seiner Startzeit. Ein Pod, der nicht läuft, wird auch aufgelistet, und beim Betreten wird gesagt, warum |
| Ein Pod | Seine Container |
| Ein Container | Seine Dateien, ab `/` |

In einem Container funktioniert alles wie in einem Docker-Container: Betrachten, Bearbeiten, Hinein- und
Herauskopieren, Verzeichnisse anlegen, Umbenennen, Löschen, Attribute, Verknüpfungen. Namespaces, Pods und Container
selbst lassen sich von hier aus nicht ändern, und eine Datei lässt sich nicht in einem Schritt von einem Container in
einen anderen verschieben (sie wird stattdessen kopiert und das Original gelöscht).

Ein Container braucht eine Shell (`sh`) und die üblichen Werkzeuge (`ls`, `stat`, `cat`), damit seine Dateien gelesen
werden können. Ein Distroless-Container (ohne Distribution gebaut) hat nichts davon, was Navigator auch sagt.

## Eine Shell in einem Container

`Extras > Remote-Shell > Kubernetes-Pod...` wählt im selben Verbindungsmanager einen Container und öffnet dort eine
Shell (`kubectl exec -it`), im gewählten Verzeichnis, mit `bash`, wenn der Container es hat. Das Fenster schließt
sich, wenn Sie die Shell verlassen; es bleibt offen, wenn `kubectl` selbst fehlgeschlagen ist, damit Sie lesen können,
warum.

## Kontexte

Der Kontext ist der Host der Adresse: `k8s://prod/...` verwendet den Kontext `prod` von `kubectl`, und ein leerer Host
(`k8s:///...`) den aktuellen Kontext. Ein Kontextname mit Doppelpunkten oder Schrägstrichen, etwa der eines
EKS-Clusters, wird in der Adresse kodiert geschrieben.
