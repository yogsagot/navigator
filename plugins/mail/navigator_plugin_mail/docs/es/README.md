# Correo

El complemento mail abre archivos de correo como Navigator abre un zip: `Enter` sobre un `.eml` (un mensaje) o un `.mbox` (un buzón de muchos) entra en él. Vea lo que contiene con `F3` y copie los adjuntos al otro panel con `F5`. Nada de su interior se puede cambiar.

## Qué hay dentro

Un `.mbox` contiene un directorio por cada mensaje, numerado en el orden en que están en el archivo, con la fecha y el asunto: `12 2026-12-01 Factura de noviembre`. Un `.eml` contiene los mismos archivos directamente.

| Archivo | Qué es |
|---|---|
| `message.txt` | De quién es y para quién, la fecha y el asunto, y luego el texto del mensaje |
| `message.html` | La versión HTML del mensaje, cuando la tiene (`F3` la muestra maquetada) |
| `message.eml` | El mensaje tal como está en el archivo, con todas sus cabeceras |
| Cada adjunto | Con su propio nombre. Dos adjuntos con el mismo nombre se numeran (`data (2).csv`); uno sin nombre se llama `attachment-N` |
| Un mensaje reenviado | Como `Subject.eml`, en el que `Enter` entra a su vez |

## Otros archivos de correo

Un archivo de correo sin una de estas extensiones (el `Inbox` de Thunderbird, un archivo suelto de un Maildir) se abre con `Ctrl+PgDn` (`Archivo > Comprimidos > Abrir comprimido`) sobre él.

Un buzón grande se lee una sola vez al abrirlo, bajo un cuadro de progreso que `Esc` detiene.

## Ajustes

`[plugin_mail] enter_opens_mail` en `navigator.ini` (activado al principio): desactivado, `Enter` sobre un `.eml` o un `.mbox` lo abre como cualquier otro archivo, en su programa de correo; `Ctrl+PgDn` sigue entrando en él. El cambio surte efecto en el siguiente inicio.
