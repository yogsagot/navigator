# Correo

O complemento mail abre os ficheiros de correo como Navigator abre un zip: `Enter` sobre un `.eml` (unha mensaxe) ou
un `.mbox` (unha caixa de correo con moitas) entra nel. Con `F3` vese o que hai dentro, e con `F5` cópianse os anexos
ao outro panel. Non se pode cambiar nada do que hai dentro.

## Que hai dentro

Un `.mbox` contén un directorio por cada mensaxe, numerados na orde en que están no ficheiro, coa data e o asunto:
`12 2026-12-01 Factura de novembro`. Un `.eml` contén os mesmos ficheiros directamente.

| Ficheiro | Que é |
|---|---|
| `message.txt` | De quen é e para quen, a data e o asunto, e despois o texto da mensaxe |
| `message.html` | A versión HTML da mensaxe, cando a ten (`F3` móstraa maquetada) |
| `message.eml` | A mensaxe tal como está no ficheiro, con todas as cabeceiras |
| Cada anexo | Co seu propio nome. Dous anexos co mesmo nome numéranse (`data (2).csv`); un sen nome chámase `attachment-N` |
| Unha mensaxe reenviada | Como `Subject.eml`, no que `Enter` entra á súa vez |

## Outros ficheiros de correo

Un ficheiro de correo sen unha destas extensións (a `Inbox` de Thunderbird, un só ficheiro dun Maildir) ábrese con
`Ctrl+PgDn` (`Ficheiro > Arquivo > Abrir arquivo`) sobre el.

Unha caixa de correo grande lese unha vez ao abrila, baixo un cadro que `Esc` detén.

## Configuración

`[plugin_mail] enter_opens_mail` en `navigator.ini` (activado ao principio): se está desactivado, `Enter` sobre un
`.eml` ou un `.mbox` ábreo como calquera outro ficheiro, no seu programa de correo; `Ctrl+PgDn` segue entrando nel. O
cambio ten efecto no seguinte inicio.
