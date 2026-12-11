# Tungumálaþjónar

Tungumálaþjónn er forrit sem skilur eitt tungumál -- Python, C, Rust, Go, TypeScript og fleiri -- og segir hvað er að
texta meðan hann er skrifaður. Með *Ritill > Valkostir > Tungumálaþjónn* kveikt opnar ritillinn textann á þjóninum
fyrir þessa skráargerð, sendir honum það sem þú skrifar og undirstrikar það sem þjónninn tilkynnir. Með *Línunúmer*
kveikt sýnir merki við hlið númersins línuna: villu, viðvörun eða athugasemd.

Þjónninn þekkir líka nöfnin í textanum: hvar hvert þeirra er skilgreint, hvar það er notað og hvað það er.

| Lykill | Hvað hann gerir |
|---|---|
| `Alt+Down` | Fara á næsta vandamál, hringinn á það fyrsta; skilaboð þess birtast í leiðinni |
| `Alt+Up` | Fara á það sem er á undan |
| `F12` | Fara þangað sem nafnið við bendilinn er skilgreint og opna skrá þess ef hún er önnur -- í verkefni (viðbótin *projects*), í flipa í glugga verkefnisins; nokkrir staðir eru boðnir í glugga |
| `Shift+F12` | Hver staður þar sem nafnið við bendilinn er notað, í glugga; veldu einn til að fara á hann |
| `Ctrl+Alt+Left` | Fara aftur þangað sem síðasta `F12` eða tilvísun var tekin frá; aftur til að fara á það sem er á undan |
| `Ctrl+Shift+I` | Það sem þjónninn segir um nafnið við bendilinn -- gerð þess, skjölun -- við hliðina á því, þar til næsti lykill er sleginn |
| `Ctrl+Space` | Nöfnin sem geta verið við bendilinn, í glugga undir honum; að skrifa þrengir listann, `Enter` setur það valda í stað nafnsins sem var byrjað á. Eitt eitt og sér fer strax inn |
| `Ctrl+Shift+Space` | Kallið sem bendillinn er í: færibreytur þess, sú sem verið er að skrifa auðkennd |
| `Ctrl+Alt+L` | Setja textann upp eins og þjónninn gerir: inndrætti, auð svæði, línuskil. Með blokk merkta, aðeins línur hennar, ef þjónninn getur það |
| `Shift+F6` | Endurnefna nafnið við bendilinn: spyr um nýja nafnið og breytir því síðan alls staðar þar sem það er notað |
| `Alt+Enter` | Það sem þjónninn býður að gera hér -- laga vandamálið undir bendlinum, taka til í innflutningi -- í glugga; veldu eitt til að framkvæma það |

Það sem þetta breytir er breytt í ritlinum, aldrei beint á disknum: skrá sem breytingin nær til og er ekki opin er
opnuð í sínum eigin glugga, textanum breytt og hann látinn óvistaður, svo þú getir skoðað hann og vistað -- eða
afturkallað þar, eitt skref fyrir hverja skrá. Útfylling sem þarfnast innflutnings kemur með hann líka, í sama
afturköllunarskrefi.

Sumt kemur af sjálfu sér meðan þú skrifar: á eftir `.` opnast gluggi með nöfnum, og á eftir `(` birtast færibreytur
kallsins við hlið bendilsins og fylgja þér frá einni til næstu meðan þú skrifar kommurnar -- hvaða stafir gera þetta er
val þjónsins.

Þetta er allt í *Ritill > Tungumálaþjónn* og, með hægri smelli í textanum, í *Verkfæri tungumálaþjóns*, ásamt
*Vandamál...* (`Ctrl+Alt+P`), sem telur upp öll vandamál í glugga til að velja eitt úr. Að láta músina hvíla á
undirstrikuðu orði sýnir líka skilaboð þess. `Ctrl+Shift+I` og `Ctrl+Shift+Space` ná aðeins til Navigator í útstöð
sem talar kitty-lyklaborðssamskiptaregluna; annars skaltu nota valmyndina.

Valkosturinn er slökktur fyrir nýjan ritil; *Tungumálaþjónn* í *Valkostir > Stillingar > Tungumálaþjónn* kveikir á
honum fyrir alla. Hvaða þjónn keyrir fyrir hvaða skrá er `lsp.ini`, við hlið `navigator.ini`, sem *Valkostir > Breyta
tungumálaþjónaskrá* opnar:

```ini
[*.py;*.pyi]
command = pylsp
language = python
roots = pyproject.toml;setup.py;.git
```

- Hver kafli er [skráargríma](../panels.md#skráamynstur); fyrsti sem passar við skrána velur þjóninn.
- `command` er skipanalína þjónsins. Tómt, eða `none`, þýðir enginn þjónn fyrir þær skrár.
- `language` er heiti málsins eins og þjónar þekkja það.
- `roots` nefnir skrárnar eða möppurnar sem marka efstu möppu verkefnis, leitað frá möppu skrárinnar upp á við.
  Þjónn er ræstur einu sinni fyrir hvert verkefni og deilt af hverri skrá í því, og stöðvaður mínútu eftir að síðustu
  skránni hans er lokað.

Skráin telur upp algengu þjónana: `pylsp`, `clangd`, `rust-analyzer`, `gopls`, `typescript-language-server`,
`bash-language-server`, `lua-language-server` og `jdtls`. Þeir eru ekki hluti af Navigator: settu upp þá sem þú
vilt. Sá sem er ekki uppsettur er nefndur einu sinni, þegar skrá biður fyrst um hann. Aðeins skrár á disknum eru
opnaðar á þjóni; skrá á fjarlægu drifi eða í safnskrá er breytt eins og áður.
