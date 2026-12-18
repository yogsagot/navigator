# Correu

El connector mail obre fitxers de correu de la mateixa manera que Navigator obre un zip: `Enter` sobre un `.eml` (un
missatge) o un `.mbox` (una bústia de molts) hi entra. Mireu què hi ha amb `F3` i copieu-ne els adjunts a l'altre plafó
amb `F5`. No s'hi pot canviar res.

## Què hi ha a dins

Un `.mbox` conté un directori per a cada missatge, numerats en l'ordre en què són al fitxer, amb la data i l'assumpte:
`12 2026-12-01 Factura de novembre`. Un `.eml` conté els mateixos fitxers directament.

| Fitxer | Què és |
|---|---|
| `message.txt` | De qui és i a qui va, la data i l'assumpte, i després el text del missatge |
| `message.html` | La versió HTML del missatge, si en té (`F3` la mostra compaginada) |
| `message.eml` | El missatge tal com és al fitxer, amb totes les capçaleres |
| Cada adjunt | Amb el seu propi nom. Dos adjunts amb el mateix nom es numeren (`data (2).csv`); un sense nom es diu `attachment-N` |
| Un missatge reenviat | Com a `Subject.eml`, on `Enter` entra al seu torn |

## Altres fitxers de correu

Un fitxer de correu sense cap d'aquestes extensions —la `Inbox` de Thunderbird, un sol fitxer d'un Maildir— s'obre amb
`Ctrl+PgDn` (`Fitxer > Arxiu > Obre l'arxiu`) a sobre.

Una bústia gran es llegeix un cop quan s'obre, sota un quadre que `Esc` atura.

## Configuració

`[plugin_mail] enter_opens_mail` a `navigator.ini` (activat al principi): si està desactivat, `Enter` sobre un `.eml` o
un `.mbox` l'obre com qualsevol altre fitxer, al vostre programa de correu; `Ctrl+PgDn` hi continua entrant. Té efecte
en el proper inici.
