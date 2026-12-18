# Caixas fortes

O complemento de caixas fortes abre caixas fortes cifradas nun panel: vostede dá o contrasinal, e o panel mostra os
ficheiros de dentro, descifrados, para traballar con eles como con calquera directorio. Ao pechar a caixa forte, esta
volve quedar cerrada.

| Tipo | Que é unha caixa forte | Que precisa |
|---|---|---|
| gocryptfs | Un directorio que contén `gocryptfs.conf` | `gocryptfs` e FUSE |
| CryFS | Un directorio que contén `cryfs.config` | `cryfs` e FUSE |
| VeraCrypt | Un ficheiro de volume, `.hc` (ou `.tc` de TrueCrypt) | `veracrypt`, e permiso para montar (pídeo mediante sudo) |

Un tipo cuxo programa non está instalado indica que hai que instalar.

## Abrir

- `Enter` sobre o `gocryptfs.conf` ou o `cryfs.config` dunha caixa forte, ou sobre un volume de VeraCrypt.
- `Disco > Complementos > Caixas fortes cifradas > Abrir caixa forte...`: a caixa forte baixo o cursor, ou o directorio
  da caixa forte no que está o panel.
- *Abrir caixa forte...* no menú do botón dereito dunha caixa forte (en *Complementos*).

O contrasinal pídese nun cadro de diálogo (de novo, se era incorrecto) e pásase á ferramenta de forma privada: nunca
aparece nunha liña de ordes que outros usuarios poidan ver. A caixa forte ábrese nun directorio privado de Navigator, e
o panel vai alí. As caixas fortes abertas aparecen na lista de `Alt+F1`/`Alt+F2`.

## Pechar

`Disco > Complementos > Caixas fortes cifradas > Pechar caixa forte` pecha a caixa forte na que está o panel (ou
pregunta cal, cando hai varias abertas), e *Pechar todas* pechaas todas. Cada panel que estea dentro dela volve
primeiro ao directorio onde está a caixa forte, para que nada a manteña aberta; unha caixa forte aínda ocupada durante
un momento téntase pechar de novo.

Cando Navigator remata, as caixas fortes que abriu péchanse. Unha caixa forte que quedou aberta por unha sesión que non
rematou normalmente arránxase no seguinte inicio.

## Configuración

En `navigator.ini`, baixo `[plugin_vaults]`:

| Opción | Que fai |
|---|---|
| `enter_opens_vault` | `Enter` sobre o ficheiro de configuración ou o volume dunha caixa forte abre a caixa forte (activado ao principio); desactivado, `Enter` ábreo como calquera ficheiro |
| `lock_on_exit` | Pecha as caixas fortes abertas cando Navigator remata (activado ao principio) |
