# HTTP-könyvtárak

A HTTP-könyvtárak bővítmény egy webkiszolgáló könyvtárlistáját nyitja meg egy panelen: azokat az oldalakat, amelyeket az Apache, az nginx, a lighttpd, a Caddy vagy a `python -m http.server` készít egy könyvtárból, például egy disztribúció tükrét, egy fordítókiszolgáló letöltéseit vagy egy kolléga megosztott mappáját. A fájljaik úgy jelennek meg, mint egy könyvtár fájljai. Az `F3` megtekint egyet, az `F5` kimásolja a fájlokat a másik panelre, az `Enter` pedig belép egy könyvtárba.

## Megnyitás

- `Eszközök > Kapcsolat > HTTP-könyvtár...`, vagy az `Alt+F1`/`Alt+F2` listájában a *Kapcsolat* alatti
  *HTTP-könyvtár...*: írja be a címet, például `https://mirror.example.org/pub/`.
- Induláskor a parancssorban: `nav https://mirror.example.org/pub/`.

Az `Alt+H` (*Bontás*) bezárja, ahogy bármely kapcsolatot.

## Mi látható

A nevek az oldal hivatkozásaiból származnak: minden hivatkozás, amely az adott könyvtárban lévő valamire mutat, egy bejegyzés, a `/` végű pedig könyvtár. A máshová mutató hivatkozások, az oldal rendező hivatkozásai és a szülőkönyvtára kimaradnak. Az idő és a méret az, amit az oldal mutat. Sok kiszolgáló kerekíti a méretet (`12K`), ezért a panel méretei közelítőek lehetnek; megtekintéskor és másoláskor a kiszolgáló pontos mérete számít.

Az `F3` egy nagy fájlt darabonként olvas, ha a kiszolgáló engedi, így a nagy fájl azonnal megnyílik. Egyébként a fájlt előbb teljes egészében letölti. Írni semmit sem lehet: a panelre másolás, a törlés, az átnevezés és a könyvtárak létrehozása szürkén, letiltva jelenik meg.

## Jelszavak

Ha a kiszolgáló jelszót kér, a címben felhasználónévnek kell szerepelnie: `https://ann@files.example.org/private/`. A Navigator ekkor bekéri a jelszót, a *Mentés a kulcstartóba* pedig megőrzi az asztal kulcstartójában. A jelszót csak annak a kiszolgálónak küldi el, és nem adja tovább oda, ahová a kiszolgáló átirányít.

Mindenhez, ami jelszót kér, inkább `https://` címet használjon: `http://` felett a jelszó titkosítatlanul utazik.
