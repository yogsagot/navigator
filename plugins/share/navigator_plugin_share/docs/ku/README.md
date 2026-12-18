# Parvekirina webê

Pêveka parvekirina webê pelan dişîne telefonekê, tabletekê an komputerekî din li ser heman torê, bê kablo, bê ewr û bê
sepan: Navigator pelan li ser rûpeleke webê ya demkî pêşkêş dike, û amûra din bi skankirina koda QR wê vedike.

## Parvekirin

Pelan (û peldankan) hilbijêre û `Amûr > Pêvek > Parvekirina webê...` hilbijêre, an *Li ser torê parve bike...* di menuya
klîka rast de (di bin *Pêvek* de). Pencereyek vedibe ku tê de ev hene:

- kodeke QR: wê bi kameraya telefonê skan bike da ku rûpel vebe;
- navnîşan, ji bo nivîsandinê di gerokê komputerekî din de (*Kopî bike* wê dixe panoyê);
- çend caran tiştek hatiye daxistin, di sernavê de û li kêleka navnîşanê.

Rûpel tiştê ku tê parvekirin rêz dike: her pel ji bo daxistinê, her peldank wekî zipeke naveroka wê, û, dema ji yekê
zêdetir hebin, her tişt wekî zipek tenê. Ji bo bidawîkirina parvekirinê pencereyê bigire an *Rawestîne* bitikîne; ew
dema ku Navigator diqede jî bi dawî dibe. Dema ku parve dike tu dikarî di Navigator de xebatê bidomînî.

## Tiştên ji bo ewlehiyê divê bên zanîn

- Navnîşan kodeke tesadufî dihewîne. Amûreke bê wê — an bi koda xelet — *not found* distîne, û tiştekî din qet nayê
  pêşkêşkirin: tenê tiştê ku te hilbijartiye, qet pelên din ên komputerê na. Girêdanek di hundirê peldankeke parvekirî
  de ku ber bi derveyî wê diçe ji zipa wê tê derxistin.
- Parvekirin tenê li ser tora herêmî ye, û tenê heta ku pencereya wê vekirî ye didome.
- Rûpel HTTP ya sade ye, ne HTTPS: her kesê li ser heman torê ku navnîşanê bibîne dikare pelan bigire. Wê li ser torekê
  bikar bîne ku tu pê bawer dikî (mal, ne Wi-Fi ya kafeyekê).
- Dîwarê agir li ser vê komputerê dikare amûrên din li derve bihêle: destûrê bide porta ku di navnîşanê de xuya dike,
  an portekê sabît saz bike (li jêr) û destûrê bide wê.

## Wergirtina pelan

Dema ku `allow_upload` vekirî be, rûpel *Send files here* (pelan bişîne vir) jî heye: pelên ku ji telefonê hatine şandin
dikevin peldanka panelê, bi navên xwe (bi hejmar, eger nav hatibe girtin), her yek ne ji sînorê mezintir. Di destpêkê
de girtî ye.

## Mîheng

Di `navigator.ini` de, di beşa `[plugin_share]` de:

| Mîheng | Çi dike |
|---|---|
| `allow_upload` | Rûpel pelên ku jê re têne şandin werdigire (di destpêkê de girtî) |
| `max_upload_mib` | Pelê herî mezin ku dikare were şandin, bi MiB (2048) |
| `address` | Navnîşana ku li ser tê parvekirin; vala, navnîşana vê komputerê li ser tora herêmî |
| `port` | Port; 0 (di destpêkê de), her portek vala |

Koda QR pakêta Python a `segno` hewce dike; bê wê pencere tenê navnîşanê nîşan dide.
