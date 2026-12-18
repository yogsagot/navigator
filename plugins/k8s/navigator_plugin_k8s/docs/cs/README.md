# Kubernetes

Zásuvný modul Kubernetes otevírá v panelu soubory uvnitř kontejnerů vašich podů, stejně jako Navigator otevírá soubory
kontejneru Docker: můžete je procházet, zobrazovat a upravovat a pomocí `F5` kopírovat soubory dovnitř i ven. Otevírá
také shell v kontejneru. Pro každý krok spouští `kubectl`, takže `kubectl` musí být nainstalovaný a nastavený pro váš
cluster (`kubectl get pods` funguje).

## Otevření podu

`Nástroje > Spojení > Pod Kubernetes...` (nebo *Pod Kubernetes...* pod *Spojení* v seznamu `Alt+F1`/`Alt+F2`)
otevře správce spojení. Pod vašimi uloženými spojeními vypíše každý běžící kontejner v podech aktuálního kontextu ve
tvaru `namespace/pod/container`; jeden zvolte a stiskněte *Připojit*. `Ctrl+R` načte seznam znovu. *Vytvořit* uchová
zvolený jako uložené spojení.

Z příkazového řádku: `nav k8s://CONTEXT/NAMESPACE/POD/CONTAINER/path`, nebo `nav k8s:///default/` pro jmenný prostor
`default` aktuálního kontextu.

## Co se zobrazuje

První tři úrovně patří clusteru:

| Kde | Co se vypisuje |
|---|---|
| Kořen | Jmenné prostory kontextu |
| Jmenný prostor | Jeho pody, každý s časem spuštění. Pod, který neběží, se také vypíše a při vstupu do něj se dozvíte proč |
| Pod | Jeho kontejnery |
| Kontejner | Jeho soubory, od `/` |

Uvnitř kontejneru funguje vše jako v kontejneru Docker: zobrazování, úpravy, kopírování dovnitř i ven, vytváření
adresářů, přejmenování, mazání, atributy, odkazy. Samotné jmenné prostory, pody a kontejnery odtud změnit nelze a
soubor nelze přesunout z jednoho kontejneru do jiného v jednom kroku (místo toho se zkopíruje a originál se smaže).

Kontejner potřebuje shell (`sh`) a obvyklé nástroje (`ls`, `stat`, `cat`), aby se daly číst jeho soubory. Kontejner
distroless (sestavený bez distribuce) nemá nic z toho, což Navigator oznámí.

## Shell v kontejneru

`Nástroje > Vzdálený shell > Pod Kubernetes...` vybere kontejner ve stejném správci spojení a otevře tam shell
(`kubectl exec -it`) ve zvoleném adresáři, s `bash`, pokud ho kontejner má. Okno se zavře, když shell opustíte;
zůstane otevřené, když selhal samotný `kubectl`, abyste si mohli přečíst proč.

## Kontexty

Kontext je hostitel adresy: `k8s://prod/...` používá kontext `prod` nástroje `kubectl` a prázdný hostitel
(`k8s:///...`) aktuální kontext. Název kontextu s dvojtečkami nebo lomítky, například název clusteru EKS, se v adrese
zapisuje zakódovaný.
