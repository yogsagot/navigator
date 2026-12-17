# Asistente

El complemento assistant pide a Claude, el modelo de IA de Anthropic, que explique archivos, que escriba un comando de shell para lo que usted describa y que redacte mensajes de commit. Solo envía algo cuando usted elige uno de sus comandos, y dice qué envía antes de la primera petición de una sesión.

Necesita una clave de API de Anthropic, de la Claude Console (`console.anthropic.com`). Defínala en `Opciones > Ajustes > Asistente` con *Clave de API...*, o en la variable de entorno `ANTHROPIC_API_KEY`. Si la herramienta de línea de comandos de Anthropic tiene la sesión iniciada (`ant auth login`), se usa esa cuando no hay ninguna clave definida. Las peticiones se facturan a la cuenta de la clave.

## Comandos

| Comando | Dónde | Qué hace |
|---|---|---|
| *Explicar este archivo* | `Utilidades > Complementos > Asistente`, el menú contextual (clic derecho) de un archivo (bajo *Complementos*) | Envía el archivo bajo el cursor y abre la explicación de Claude en el visor: qué es el archivo, cómo está construido, qué destaca en él |
| *Resumir este archivo* | Los mismos | Lo esencial del archivo en unas pocas frases y sus puntos principales |
| *Comando a partir de una descripción...* | `Utilidades > Complementos > Asistente` | Pregunta qué debe hacer el comando y pone el comando que escribe Claude en la línea de comandos, con una nota que dice qué hace. **No se ejecuta**: léalo, cámbielo si lo necesita y pulse `Enter` usted mismo |
| *Sugerir mensaje (Asistente)...* | La ventana de Commit del complemento git, menú `Git` | Envía lo que está preparado (`git diff --cached`) y pone el mensaje que escribe Claude en la línea del mensaje. Edítelo antes de hacer el commit |

Las respuestas de *Explicar* y *Resumir* son páginas Markdown que se guardan en el directorio de caché de Navigator, de modo que puede volver a abrirlas desde `Historial de visualización`.

## Qué se envía

- *Explicar* y *Resumir*: el nombre del archivo y su texto. Si un archivo es mayor que el límite de los ajustes (256 KiB al principio), se le pregunta: puede enviar su primera parte o nada. Los archivos binarios no se envían.
- *Comando a partir de una descripción*: lo que usted escribió, la ruta del directorio del panel activo, el nombre de su shell y el de su sistema operativo. Ningún nombre de archivo ni contenido de archivo.
- *Sugerir mensaje*: los cambios preparados, hasta el mismo límite.

La primera petición de cada sesión de Navigator pregunta antes de enviar, indicando qué se envía y el modelo. No se envía nada cuando Navigator arranca, cuando se lista un directorio ni cuando usted visualiza un archivo.

Cuando el modelo se niega a responder, se le informa. Con Opus y Sonnet, la petición lleva el respaldo del lado del servidor de Anthropic: si un modelo se niega por motivos de seguridad, responde en su lugar otro que elige Anthropic, dentro de la misma petición.

## Ajustes

`Opciones > Ajustes > Asistente`:

| Ajuste | Qué hace |
|---|---|
| *Modelo* | Claude Opus 5.5 (el más capaz, al principio), Sonnet 5.5 (más rápido, a mitad de precio) o Haiku 5.5 (el más rápido y barato) |
| *Esfuerzo* | Cuánto piensa el modelo antes de responder. *Medio* al principio; *Alto* es más lento y cuesta más, *Bajo* es más rápido |
| *Tamaño máximo enviado de un archivo* | El límite a partir del cual se pregunta por un archivo, en KiB |
| *Preguntar antes de la primera petición de una sesión* | Desactivado, no se pregunta nada salvo que un archivo sea demasiado grande |
| *Clave de API...* | Define la clave, que se guarda en el llavero del escritorio cuando *Guardar en el llavero* está marcado y, si no, en `navigator.ini` como texto sin cifrar. Una clave vacía la elimina. La línea de al lado dice de dónde viene la clave en uso |
