# Caixes fortes

El connector de caixes fortes obre caixes fortes xifrades en un plafó: doneu la contrasenya i el plafó mostra els
fitxers que contenen, desxifrats, per treballar-hi com en qualsevol directori. Tancar la caixa forta la torna a tancar.

| Tipus | Què és una caixa forta | Què cal |
|---|---|---|
| gocryptfs | Un directori que conté `gocryptfs.conf` | `gocryptfs` i FUSE |
| CryFS | Un directori que conté `cryfs.config` | `cryfs` i FUSE |
| VeraCrypt | Un fitxer de volum, `.hc` (o el `.tc` de TrueCrypt) | `veracrypt` i permís per muntar (el demana per mitjà de sudo) |

Un tipus el programa del qual no està instal·lat diu què cal instal·lar.

## Obrir

- `Enter` sobre el `gocryptfs.conf` o el `cryfs.config` d'una caixa forta, o sobre un volum de VeraCrypt.
- `Disc > Connectors > Caixes fortes xifrades > Obre una caixa forta...`: la caixa forta sota el cursor, o el directori
  de la caixa forta on és el plafó.
- *Obre una caixa forta...* al menú contextual d'una caixa forta (sota *Connectors*).

La contrasenya es demana en un quadre de diàleg (de nou, si era incorrecta) i es passa a l'eina en privat: no apareix
mai en una línia d'ordres que altres usuaris puguin veure. La caixa forta s'obre en un directori privat de Navigator, i
el plafó hi va. Les caixes fortes obertes apareixen a la llista d'`Alt+F1`/`Alt+F2`.

## Tancar

`Disc > Connectors > Caixes fortes xifrades > Tanca la caixa forta` tanca la caixa forta on és el plafó (o pregunta
quina, quan n'hi ha diverses d'obertes), i *Tanca-les totes* les tanca totes. Cada plafó que hi és dins torna primer al
directori on hi ha la caixa forta, perquè res no la mantingui oberta; una caixa forta encara ocupada un moment es torna
a intentar.

Quan Navigator es tanca, les caixes fortes que ha obert es tanquen. Una caixa forta que ha quedat oberta per una sessió
que no va acabar normalment es posa en ordre en la següent inicialització.

## Configuració

A `navigator.ini`, sota `[plugin_vaults]`:

| Paràmetre | Què fa |
|---|---|
| `enter_opens_vault` | `Enter` sobre el fitxer de configuració o el volum d'una caixa forta obre la caixa forta (activat al principi); desactivat, `Enter` l'obre com qualsevol fitxer |
| `lock_on_exit` | Tanca les caixes fortes obertes quan Navigator es tanca (activat al principi) |
