# HTTP-mappen

De plugin HTTP-mappen opent de maplijst van een webserver in een paneel: de pagina's die Apache, nginx, lighttpd, Caddy of `python -m http.server` van een map maken, zoals de spiegel van een distributie, de downloads van een buildserver of de gedeelde map van een collega. Hun bestanden worden opgesomd zoals die van een map. `F3` bekijkt er een, `F5` kopieert bestanden naar het andere paneel, en `Enter` gaat een map in.

## Er een openen

- `Hulpmiddelen > Link > HTTP-map...`, of *HTTP-map...* onder *Link* in de lijst van `Alt+F1`/`Alt+F2`: typ het adres, zoals `https://mirror.example.org/pub/`.
- Op de opdrachtregel bij het starten: `nav https://mirror.example.org/pub/`.

`Alt+H` (Verbinding verbreken) sluit hem, zoals elke link.

## Wat er getoond wordt

De namen komen uit de links van de pagina: elke link naar iets in die map is een item, en een link die op `/` eindigt, is een map. Links naar elders, de sorteerlinks van de pagina en de bovenliggende map worden weggelaten. De tijd en grootte zijn wat de pagina toont. Veel servers ronden de grootte af (`12K`), dus de groottes in het paneel kunnen bij benadering zijn; de grootte die bij bekijken of kopiëren wordt gebruikt, is de exacte van de server.

`F3` leest een groot bestand stuk voor stuk als de server dat toestaat, zodat een groot bestand meteen opent. Anders wordt het bestand eerst in zijn geheel opgehaald. Er kan niets worden geschreven: naar het paneel kopiëren, verwijderen, hernoemen en mappen maken zijn grijs.

## Wachtwoorden

Een server die om een wachtwoord vraagt, heeft een gebruikersnaam in het adres nodig: `https://ann@files.example.org/private/`. Navigator vraagt dan om het wachtwoord, en *Opslaan in sleutelbos* bewaart het in de sleutelbos van het bureaublad. Het wordt alleen naar die server gestuurd, en niet doorgegeven aan waarheen de server ook doorverwijst.

Geef de voorkeur aan `https://`-adressen voor alles wat een wachtwoord nodig heeft: over `http://` gaat het wachtwoord onversleuteld.
