# Buýruk setiri we konsol

Panelleriň aşagynda buýruk setiri, penjireleriň aňyrsynda bolsa konsol bar: şellyňyz işleýän terminal.

## Buýruk setiri

Panelde klawiatura bar wagty ýazýan zadyňyz buýruk setirine düşýär. `Enter` ony şelde, işjeň paneliň bukjasynda
işledýär, çykyş bolsa konsolda görünýär.

![Buýruk setirinde 'cat s' ýazylan we ony tamamlaýan iki adyň sanawy](shots/completion.svg)

| Düwme | Näme edýär |
|---|---|
| `Enter` | Buýrugy işletmek |
| `Ctrl+Enter` | Kursoryň astyndaky faýlyň adyny setire goýmak |
| `Ctrl+E`, `Ctrl+X` | Öňki we indiki buýruga ýat getirmek |
| `Tab` | Setirde tekst bar wagty ýazylýan sözi tamamlamak |
| `Esc` | Setiri arassalamak |

Setirde tekst bar wagty `Left`, `Right`, `Home` we `End` ony düzedýär. Panelde programmanyň üstünde `Enter` ony işledýär.

Buýrukdan soň paneller bukjalaryny täzeden okaýar, buýruk bukjany üýtgeden bolsa, işjeň panel şele eýerýär.

## Konsol

`Ctrl+O` penjireleri gizleýär we konsoly görkezýär; `Ctrl+O` ýene basylsa olar yzyna gelýär. Penjireler gizlin wagty
düwmeler şele, ýa-da onda işleýän programma gidýär.

![Konsol: şeliň çakylygynda ýazylan iki buýruk, ls -l we git status --short, olaryň çykyşy we aşakda buýruk setiri](shots/console.svg)

`Shift+PgUp` we `Shift+PgDn` konsolyň görkezen zatlaryny yza tarap aýlaýar, `Shift+Up` we `Shift+Down` bolsa bir setirden aýlaýar.

Konsolda programma işleýän wagty ol `F1` we `F10` goşmak bilen her düwmäni alýar; ilki programmadan öz usuly bilen çykyň.

## Penjirede buýruk

Buýruk konsolda däl-de, panellerin ýanyndaky öz penjiresinde işledilip bilner. Buýruk setirini `&` bilen başlaň ýa-da
`Enter`-iň ýerine `Shift+Enter` basyň.

![ssh backup@files.example.org atly penjirede uzak gabyk: serweriň salamy we df buýrugy bilen onuň çykyşy](shots/command-window.svg)

Penjiredäki programma başga penjirä geçirýän düwmelerden başga her düwmäni alýar. Ol gutarandan soň penjire çykyşyny
saklaýar we ady onuň nähili gutarandygyny aýdýar; `Esc` ýa-da `Enter` ony ýapýar. Programma işleýän wagty penjireni
ýapmak programmany gutarýar.

*Gurallar > Uzak gabyk* şeýle penjirede serwerde, konteýnerde ýa-da enjamda gabyk açýar.

## Buýruk işletmek

*Faýl > OS buýrugyny ýerine ýetirmek* buýruk setiriniň taryhyny paýlaşýan setirde buýruk soraýar.

- *Penjirede* ony konsolda däl-de, öz penjiresinde işledýär.
- *Uly* şol penjireni bütin iş stolunyň üstünde açýar.
- *Modal* penjire ýapylýança klawiaturany şol penjirede saklaýar.

## Buýruklaryň taryhy

`Alt+F8` ýa-da *Gurallar > Buýruklaryň taryhy* ýazan buýruklaryňyzy sanaýar, iň täzesi soňda.

![Buýruklaryň taryhy dialogy: alty buýruk, birinjisi saklanan diýip bellenen, we Işletmek, Taşlamak, Üýtgetmek, Pozmak we Bes et düwmeleri](shots/command-history.svg)

- *Işletmek* ýa-da `Enter` kursoryň astyndaky buýrugy işledýär.
- *Taşlamak* ony işletmän buýruk setirine goýýar.
- *Üýtgetmek* ony dialogda üýtgedýär; üýtgedilen buýruk iň täzesi bolýar.
- *Pozmak* ýa-da `Del` ony taryhdan aýyrýar.

Sanawda ýazylanlar onuň ýokarsyndaky *Süzgüç* setirine düşýär, sanaw diňe şol teksti öz içinde saklaýan buýruklary,
harp registrine seretmän, görkezýär; `Esc` ony arassalaýar, ýanyndaky *X* hem şeýle edýär.

*Gurallar > Taryhda göwnejaý gözleg*, `Alt+Shift+F8`, bu ýerde we şelde ýazylan buýruklarda `fzf` bilen gözleýär.

## Faýl taryhlary

`Alt+PgDn` ozal görlen faýllary, `Alt+PgUp` bolsa ozal düzedilen faýllary sanaýar; olar *Gurallar* menýusyndaky *Faýllary göriş taryhy* we
*Faýllary düzediş taryhy*. *Açmak* kursoryň astyndaky faýly ýene açýar, *Ýazgyny pozmak* ony sanawdan aýyrýar.
