# Reversi

Lojë me tabelë për dy palë, e errët dhe e çelët. Luani kundër kompjuterit ose kundër një personi tjetër në të njëjtën
tastierë. Zgjidhni `≡ > Lojëra > Reversi`.

## Rregullat

Çdo lëvizje vendos një gur me ngjyrën tuaj në një kuti bosh, në mënyrë që ai të zërë midis vetes dhe një guri tjetër
tuajin një vijë të drejtë (horizontale, vertikale ose diagonale) gurësh të palës tjetër. Çdo gur i zënë kthehet në
ngjyrën tuaj. Pala e errët lëviz e para. Një palë që nuk ka lëvizje kalon; kur asnjëra palë nuk mund të lëvizë, loja
mbaron dhe fiton pala me më shumë gurë.

## Si luhet

Kutitë ku mund të lëvizni shënohen me një pikë të vogël.

| Tasti | Çfarë bën |
|---|---|
| Shigjetat | Lëvizin kursorin |
| `Enter`, `Space` | Luan në kutinë e kursorit |
| `Ctrl+Z`, `Alt+Backspace` | Zhbëj: kundër kompjuterit, deri te lëvizja juaj e fundit |
| `F2` | Lojë e re |
| `F4` | Rekordi juaj kundër kompjuterit |
| `F5` | Cilësime |
| `Esc` | Mbyll dritaren |

Një klikim mbi një kuti luan aty. Gurët e secilës palë numërohen mbi tabelë. Poshtë saj dritarja tregon kush e ka
radhën, në cilën kuti luajti kompjuteri, kur një palë kalon dhe kush fitoi. Lëvizja e fundit e kompjuterit shfaqet me
një ngjyrë tjetër.

## Rekordi

Lojërat që keni fituar, humbur dhe barazuar kundër kompjuterit ruhen për çdo forcë.

## Cilësime

| Zgjedhja | Çfarë bën |
|---|---|
| Kundërshtari | Kompjuteri, ose një person tjetër (luani me radhë në tastierë) |
| Forca | E lehtë (shikon një lëvizje përpara dhe nuk ka gjithmonë të drejtë), Normale (tri lëvizje përpara), E fortë (mendon deri në një sekondë për lëvizje, aq larg përpara sa arrin) |
| Ju luani | E errët, që lëviz e para, ose E çelët |

OK nis një lojë të re. Ruhen në `navigator.ini` nën `[plugin_reversi]`.
