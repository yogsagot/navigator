# Kömekçi

Kömekçi plagini Anthropic-iň emeli aň modeli Claude-dan faýllary düşündirmegi, siziň beýan edýän işiňiz üçin shell buýrugyny ýazmagy we commit habarlaryny ýazmagy haýyş edýär. Ol diňe siz onuň buýruklarynyň birini saýlanyňyzda bir zat iberýär we seansyň ilkinji haýyşyndan öň näme iberýändigini aýdýar.

Size Claude Console-dan (`console.anthropic.com`) alnan Anthropic API açary gerek. Ony `Parametrler > Sazlamalar > Kömekçi` içinde *API açary...* bilen ýa-da `ANTHROPIC_API_KEY` gurşaw üýtgeýäninde beliläň. Eger Anthropic-iň buýruk setiri guralynda ulgama girlen bolsa (`ant auth login`), açar bellenmedik ýagdaýynda şol ulanylýar. Haýyşlaryň tölegi açaryň hasabyna ýazylýar.

## Buýruklar

| Buýruk | Nirede | Näme edýär |
|---|---|---|
| *Bu faýly düşündirmek* | `Gurallar > Plaginler > Kömekçi`, faýlyň sag düwme menýusy (*Plaginler* bölüminde) | Kursordaky faýly iberýär we Claude-yň düşündirişini görüjide açýar: faýlyň näme bolýandygy, nähili düzülendigi, nämäniň göze ilýändigi |
| *Bu faýly gysgaça beýan etmek* | Şol ýerlerde | Faýlyň manysy birnäçe sözlemde we onuň esasy nokatlary |
| *Beýandan buýruk...* | `Gurallar > Plaginler > Kömekçi` | Buýrugyň näme etmelidigini soraýar we Claude-yň ýazan buýrugyny näme edýändigini aýdýan bellik bilen buýruk setirine goýýar. **Ol işledilmeýär**: ony okaň, gerek bolsa üýtgediň we `Enter` düwmesine özüňiz basyň |
| *Habary teklip etmek (Kömekçi)...* | git plagininiň Commit penjiresi, `Git üýtgeşmeleri` menýusy | Taýýarlanany (`git diff --cached`) iberýär we Claude-yň ýazan habaryny habar setirine goýýar. Commit etmezden öň ony redaktirläň |

*Düşündirmek* we *Gysgaça beýan etmek* jogaplary Navigator-yň keş katalogynda saklanýan Markdown sahypalarydyr, şonuň üçin olary `Faýllary göriş taryhy` arkaly täzeden açyp bilersiňiz.

## Näme iberilýär

- *Düşündirmek* we *Gysgaça beýan etmek*: faýlyň ady we teksti. Sazlamalardaky çäkden (başda 256 KiB) uly faýl barada sizden soralýar: onuň ilkinji bölegini iberip ýa-da hiç zat ibermän bilersiňiz. Ikilik faýllar iberilmeýär.
- *Beýandan buýruk*: siziň ýazanyňyz, işjeň paneliň katalog ýoly, shell-iňiziň we operasion ulgamyňyzyň ady. Hiç hili faýl ady we hiç hili faýl mazmuny iberilmeýär.
- *Habary teklip etmek*: taýýarlanan üýtgeşmeler, şol bir çäge çenli.

Her Navigator seansynyň ilkinji haýyşy ibermezden öň näme iberilýändigini we modeli atlandyryp soraýar. Navigator açylanda, katalog sanawlananda ýa-da siz faýly göreniňizde hiç zat iberilmeýär.

Model jogap bermekden ýüz öwürende, bu barada size aýdylýar. Opus we Sonnet bilen haýyş Anthropic-iň serwer tarapyndaky ätiýaçlygyny öz içine alýar: eger bir model howpsuzlyk sebäpli ýüz öwürse, şol bir haýyşyň içinde Anthropic-iň saýlan başga bir modeli onuň ýerine jogap berýär.

## Sazlamalar

`Parametrler > Sazlamalar > Kömekçi`:

| Sazlama | Näme edýär |
|---|---|
| *Model* | Claude Opus 5.5 (iň ukyplysy, başda), Sonnet 5.5 (has çalt, ýarym bahasyna) ýa-da Haiku 5.5 (iň çalt we iň arzan) |
| *Tagalla* | Modeliň jogap bermezden öň näçe pikirlenýändigi. Başda *Orta*; *Ýokary* has haýal we has gymmat, *Pes* has çalt |
| *Iberilýän faýlyň iň köp ölçegi* | KiB-de çäk, ondan uly faýl barada soralýar |
| *Seansyň ilkinji haýyşyndan öň soramak* | Öçürilen bolsa, faýl gaty uly bolmasa hiç zat soralmaýar |
| *API açary...* | Açary belleýär; *Açarlar toplumyna ýazmak* bellenen bolsa, ol iş stolunyň açarlar toplumynda, bolmasa `navigator.ini` içinde ýönekeý tekst görnüşinde saklanýar. Boş açar ony aýyrýar. Onuň ýanyndaky setir ulanylýan açaryň nireden gelýändigini aýdýar |
