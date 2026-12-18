# Bóvedas

El complemento de bóvedas abre bóvedas cifradas en un panel: usted da la contraseña, y el panel muestra los archivos que contienen, descifrados, para trabajar con ellos como en cualquier directorio. Al bloquear la bóveda, se cierra de nuevo.

| Tipo | Qué es una bóveda | Necesita |
|---|---|---|
| gocryptfs | Un directorio que contiene `gocryptfs.conf` | `gocryptfs` y FUSE |
| CryFS | Un directorio que contiene `cryfs.config` | `cryfs` y FUSE |
| VeraCrypt | Un archivo de volumen, `.hc` (o `.tc` de TrueCrypt) | `veracrypt`, y permiso para montar (lo pide mediante sudo) |

Un tipo cuyo programa no está instalado indica qué hay que instalar.

## Abrir bóveda

- `Enter` sobre el `gocryptfs.conf` o el `cryfs.config` de una bóveda, o sobre un volumen de VeraCrypt.
- `Disco > Complementos > Bóvedas cifradas > Abrir bóveda...`: la bóveda bajo el cursor, o el directorio de bóveda en el que está el panel.
- *Abrir bóveda...* en el menú contextual (bajo *Complementos*) de una bóveda.

La contraseña se pide en un cuadro (otra vez, si era incorrecta) y se entrega a la herramienta de forma privada: nunca aparece en una línea de órdenes que otros usuarios puedan ver. La bóveda se abre en un directorio privado de Navigator, y el panel va allí. Las bóvedas abiertas aparecen en el cuadro de `Alt+F1`/`Alt+F2`.

## Bloquear bóveda

`Disco > Complementos > Bóvedas cifradas > Bloquear bóveda` bloquea la bóveda en la que está el panel (o pregunta cuál, cuando hay varias abiertas), y *Bloquear todas* las bloquea todas. Cada panel que esté dentro vuelve primero al directorio donde está la bóveda, para que nada la mantenga abierta; una bóveda todavía ocupada por un momento se vuelve a intentar.

Al salir de Navigator, las bóvedas que abrió se bloquean. Una bóveda que quedó abierta por una sesión que no terminó con normalidad se pone en orden en el siguiente inicio.

## Ajustes

En `navigator.ini`, en `[plugin_vaults]`:

| Ajuste | Qué hace |
|---|---|
| `enter_opens_vault` | `Enter` sobre el archivo de configuración o el volumen de una bóveda abre la bóveda (activado al principio); desactivado, `Enter` lo abre como cualquier archivo |
| `lock_on_exit` | Bloquea las bóvedas abiertas al salir de Navigator (activado al principio) |
