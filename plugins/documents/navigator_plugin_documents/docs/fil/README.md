# Mga dokumento

Pinapabasa ng documents plugin sa F3 ang mga libro, mga office document, mga notebook, reStructuredText at PDF.
Bumubukas ang mga ito sa *Tanaw na markup* ng viewer, nakaayos gaya ng isang HTML na pahina: mga heading, mga talata,
mga listahan, mga talahanayang iginuhit gamit ang mga box character, at mga link na masusundan mo. Ibinabalik ng
`Shift+F3`, o ng `Tingnan > Tanaw na markup`, sa sariling mga byte ng file.

| Mga file | Ano ang ipinapakita |
|---|---|
| `.epub` | Isang EPUB na libro: ang pamagat nito, saka bawat kabanata ayon sa pagkakasunod ng pagbasa |
| `.docx`, `.docm`, `.dotx`, `.dotm` | Isang Word na dokumento: mga heading, mga may-numero at may-bullet na listahan, mga talahanayan, bold at italic, mga link, saka ang mga footnote at endnote |
| `.odt`, `.ott` | Isang OpenDocument na teksto: mga heading, mga listahan, mga talahanayan, mga link, saka ang mga tala |
| `.ods`, `.ots` | Isang OpenDocument na spreadsheet: bawat sheet ay isang heading at isang talahanayan ng ipinapakita ng mga cell nito, hanggang 2000 row at 256 column |
| `.odp`, `.otp` | Isang OpenDocument na presentation: bawat slide ay isang heading at ang teksto nito |
| `.fb2`, `.fb2.zip` | Isang FictionBook na libro: pamagat, mga may-akda, anotasyon, saka ang mga kabanata, tula at epigraph nito |
| `.ipynb` | Isang Jupyter notebook: ang mga Markdown cell nito, bawat code cell na kinulayan ayon sa wika ng kernel, at ang inilimbag ng cell |
| `.rst`, `.rest` | Isang reStructuredText na pahina: mga section, listahan, talahanayan, literal block at link, na binasa ng docutils |
| `.pdf` | Ang teksto ng isang PDF, pahina por pahina, na binasa ng pypdf. Hindi isinasama ang mga larawan, at hindi nahahanap ng `F7` ang teksto ng PDF, na naka-pack sa loob ng file |

Hindi ipinapakita ang inaayos ng isang word processor — mga font, page break, larawan, column; ang isang larawan ay
ang paglalarawan nito sa loob ng bracket, kung mayroon. Bumubukas ang file na hanggang 64 MiB; ang teksto lang nito ang
binabasa.

Ang file na hindi tugma sa sinasabi ng pangalan nito, o sira, ay bumubukas bilang pahinang nagsasabi kung bakit. Ganoon
din ang dokumentong naka-encrypt, o ang dokumentong ang mga bahagi ay mag-a-unpack nang higit na mas malaki kaysa sa
laman ng file.

## Mga Setting

Sinasabi ng *Mga opsyon > Mga Setting > Mga dokumento* kung nire-render ng F3 ang reStructuredText at PDF, at kung
aling mga pangalan ng file ang kinukuha ng bawat isa, bilang mga mask na hinihiwalay ng `;`. Ang format na naka-off ay
bumubukas bilang sariling teksto ng file. Umiiral ang mga pagbabago mula sa susunod na file na bubuksan ng F3.
