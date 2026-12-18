# Kubernetes

Wtyczka Kubernetes otwiera w panelu pliki wewnątrz kontenerów twoich podów, tak jak Navigator otwiera pliki kontenera Docker: możesz je przeglądać, wyświetlać i edytować oraz kopiować pliki do środka i na zewnątrz klawiszem `F5`. Otwiera także powłokę w kontenerze. Do każdego kroku uruchamia `kubectl`, więc `kubectl` musi być zainstalowany i skonfigurowany dla twojego klastra (`kubectl get pods` działa).

## Otwieranie poda

`Narzędzia > Połączenie > Pod Kubernetes...` (lub *Pod Kubernetes...* w sekcji *Połączenie* listy `Alt+F1`/`Alt+F2`) otwiera menedżer połączeń. Pod zapisanymi połączeniami wymienia każdy działający kontener w podach bieżącego kontekstu, jako `namespace/pod/container`; wybierz jeden i *Połącz*. `Ctrl+R` odczytuje listę ponownie. *Nowe* zachowuje wybrany jako zapisane połączenie.

Z wiersza poleceń: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path` lub `nav k8s:///default/` dla przestrzeni nazw `default` bieżącego kontekstu.

## Co jest pokazywane

Pierwsze trzy poziomy należą do klastra:

| Gdzie | Co jest wymienione |
|---|---|
| Korzeń | Przestrzenie nazw kontekstu |
| Przestrzeń nazw | Jej pody, każdy z czasem, kiedy wystartował. Pod, który nie działa, też jest wymieniony, a wejście do niego mówi dlaczego |
| Pod | Jego kontenery |
| Kontener | Jego pliki, od `/` |

Wewnątrz kontenera wszystko działa jak w kontenerze Docker: przeglądanie, edycja, kopiowanie do środka i na zewnątrz, tworzenie katalogów, zmiana nazw, usuwanie, atrybuty, dowiązania. Samych przestrzeni nazw, podów i kontenerów nie można stąd zmieniać, a pliku nie da się przenieść z jednego kontenera do innego w jednym kroku (zamiast tego jest kopiowany, a oryginał usuwany).

Kontener potrzebuje powłoki (`sh`) i zwykłych narzędzi (`ls`, `stat`, `cat`), żeby jego pliki dało się odczytać. Kontener distroless (sam program, bez dystrybucji) nie ma żadnego z nich, o czym Navigator informuje.

## Powłoka w kontenerze

`Narzędzia > Zdalna powłoka > Pod Kubernetes...` wybiera kontener w tym samym menedżerze połączeń i otwiera tam powłokę (`kubectl exec -it`), w wybranym katalogu, z `bash`, gdy kontener go ma. Okno zamyka się, gdy opuścisz powłokę; zostaje otwarte, gdy sam `kubectl` się nie powiódł, żebyś mógł przeczytać dlaczego.

## Konteksty

Kontekst to host adresu: `k8s://prod/...` używa kontekstu `prod` narzędzia `kubectl`, a pusty (`k8s:///...`) bieżącego kontekstu. Nazwa kontekstu z dwukropkami lub ukośnikami, taka jak nazwa klastra EKS, jest zapisywana w adresie w postaci zakodowanej.
