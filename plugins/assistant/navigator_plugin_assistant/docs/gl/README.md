# Asistente

O complemento assistant pídelle a Claude, o modelo de IA de Anthropic, que explique ficheiros, que escriba unha orde
de shell para o que vostede describa e que escriba mensaxes de commit. Só envía algo cando escolle unha das súas
ordes, e antes da primeira petición de cada sesión di o que envía.

Necesita unha clave da API de Anthropic, da Claude Console (`console.anthropic.com`). Configúrea en
`Opcións > Configuración xeral > Asistente` con *Clave da API...*, ou na variable de contorno `ANTHROPIC_API_KEY`. Se a
ferramenta de liña de ordes de Anthropic ten a sesión iniciada (`ant auth login`), úsase esta cando non hai ningunha
clave configurada. As peticións cóbranse á conta da clave.

## Ordes

| Orde | Onde | Que fai |
|---|---|---|
| *Explicar este ficheiro* | `Utilidades > Complementos > Asistente`, o menú do botón dereito dun ficheiro (baixo *Complementos*) | Envía o ficheiro baixo o cursor e abre a explicación de Claude no visor: que é o ficheiro, como está construído, que destaca nel |
| *Resumir este ficheiro* | Os mesmos | A esencia do ficheiro en poucas frases e os seus puntos principais |
| *Orde a partir dunha descrición...* | `Utilidades > Complementos > Asistente` | Pregunta que debe facer a orde e pon a orde que escribe Claude na liña de ordes, cunha nota que di o que fai. **Non se executa**: léaa, cámbiea se o necesita e prema `Enter` vostede mesmo |
| *Suxerir mensaxe (Asistente)...* | O menú `Git` da xanela de commit do complemento git | Envía o que está preparado (`git diff --cached`) e pon a mensaxe que escribe Claude na liña da mensaxe. Edítea antes de facer o commit |

As respostas de *Explicar* e *Resumir* son páxinas Markdown, gardadas no directorio de caché de Navigator, polo que
pode abrilas de novo desde `Historial de visualización`.

## Que se envía

- *Explicar* e *Resumir*: o nome do ficheiro e o seu texto. Por un ficheiro maior ca o límite da configuración
  (256 KiB ao principio) pregúntase: pode enviar a súa primeira parte ou nada. Os ficheiros binarios non se envían.
- *Orde a partir dunha descrición*: o que escribiu, a ruta do directorio do panel activo, o nome da súa shell e do seu
  sistema operativo. Ningún nome de ficheiro e ningún contido de ficheiro.
- *Suxerir mensaxe*: os cambios preparados, ata o mesmo límite.

A primeira petición de cada sesión de Navigator pregunta antes de enviar, indicando o que se envía e o modelo. Non se
envía nada cando Navigator se inicia, cando se lista un directorio nin cando ve un ficheiro.

Cando o modelo se nega a responder, indícaselle. Con Opus e Sonnet, a petición leva a alternativa do lado do servidor
de Anthropic: se un modelo se nega por motivos de seguridade, responde no seu lugar outro que escolle Anthropic, dentro
da mesma petición.

## Configuración

`Opcións > Configuración xeral > Asistente`:

| Opción | Que fai |
|---|---|
| *Modelo* | Claude Opus 5.5 (o máis capaz, ao principio), Sonnet 5.5 (máis rápido, á metade de prezo) ou Haiku 5.5 (o máis rápido e barato) |
| *Esforzo* | Canto pensa o modelo antes de responder. *Medio* ao principio; *Alto* é máis lento e custa máis, *Baixo* é máis rápido |
| *Máximo enviado dun ficheiro* | O límite a partir do cal se pregunta por un ficheiro, en KiB |
| *Preguntar antes da primeira petición dunha sesión* | Desactivado, non se pregunta nada salvo que un ficheiro sexa grande de máis |
| *Clave da API...* | Configura a clave, gardada no anel de claves do escritorio cando *Gardar no anel de claves* está marcado, se non en `navigator.ini` como texto simple. Unha clave baleira elimínaa. A liña do lado di de onde vén a clave en uso |
