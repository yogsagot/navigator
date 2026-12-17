# Cliente API

![Unha petición no cliente API: o método e o URL, o contorno, as páxinas da petición e o JSON que volveu](shots/api-request.svg)

O cliente API envía peticións HTTP e mostra o que volve, como fan Postman e Bruno. Garda as peticións como o fai
Bruno: unha **colección** é un cartafol cun ficheiro `bruno.json`, e cada petición é nel un ficheiro de texto
`.bru`, de xeito que unha colección pode percorrerse nun panel, gardarse en git e abrirse tamén en Bruno.

`Enter` sobre un ficheiro `.bru` abre a petición na súa xanela. *Utilidades > Complementos > Cliente API* ten o
resto:

| Elemento | Que fai |
|---|---|
| *Nova petición...* | Unha petición no directorio do panel, co nome que se dá nunha caixa. Un directorio que non está en ningunha colección pasa a ser unha |
| *Importar cURL...* | Unha orde `curl`, pegada, aberta como petición nova |
| *Importar Postman...* | Unha colección de Postman (v2.1) convertida en colección nun cartafol novo do directorio do panel |
| *Importar OpenAPI...* | Un documento OpenAPI 3 (JSON ou YAML) convertido en colección: unha petición por operación, un cartafol por etiqueta, un contorno por servidor |
| *Contornos...* | Os contornos da colección na que está o panel |
| *Historial...* | O que se enviou, o máis recente primeiro |

## A xanela da petición

A liña de arriba ten o método, o URL e *Enviar*; a de debaixo, o **contorno** do que se enchen as `{{variables}}`
da petición. Debaixo están as páxinas da petición:

- *Parámetros*: a consulta (query). Segue o URL, e o URL séguea a ela.
- *Cabeceiras*: as cabeceiras propias da petición. As dos seus cartafoles e as da colección (`folder.bru`,
  `collection.bru`) engádense ao enviala, e gañan as da propia petición.
- *Corpo*: o seu tipo -- ningún, JSON, texto, XML, un formulario codificado como URL ou un formulario multipart -- e
  o seu texto, no editor, ou os seus campos. Un campo multipart cuxo valor é `@file(path)` envía ese ficheiro.
- *Autenticación*: ningunha, *inherit* (a do cartafol ou a da colección), Basic, Bearer, unha chave de API nunha
  cabeceira ou na consulta, ou as client credentials de OAuth2, cuxo token se obtén unha vez e se garda ata que
  caduca.
- *Variables*: as variables propias da petición.

Nunha páxina de liñas, `Ins` engade unha, `Enter` edítaa, `Del` bórraa e `Space` cámbiaa entre enviada e gardada
pero non enviada, como fan os botóns xunto á lista.

Debaixo das páxinas está o que volveu: o estado, o tempo que levou e o tamaño, despois o corpo -- o JSON sangrado e
coloreado, Markdown e HTML mostrados como os mostra `F3` -- e as cabeceiras. Unha variable que nada define nómease
xunto ao contorno e envíase tal como está escrita.

| Tecla | Que fai |
|---|---|
| `Ctrl+Enter` | Envía a petición. *Petición > Parar* deténa |
| `F2` | Garda a petición no seu ficheiro `.bru`. Unha petición nunca gardada pide un nome |
| `F3` | O corpo da resposta nunha xanela do visor |
| `Shift+F3` | Un corpo JSON como a árbore de datos de `F3` |
| `Shift+F2` | Garda o corpo da resposta nun ficheiro |

*Petición > Copiar como cURL* pon a petición no portapapeis como unha orde `curl`, coas variables enchidas e a
autenticación engadida. Ao gardar consérvase o que a xanela non mostra: unha colección feita en Bruno mantén os seus
scripts e probas, que o cliente API non executa.

## Variables e contornos

`{{name}}` no URL, nunha cabeceira, nun campo ou no corpo énchese ao enviar a petición, a partir do primeiro destes
lugares que o define: as variables propias da petición, as dos seus cartafoles (o máis próximo primeiro), o contorno
escollido e, por último, as da propia colección. `{{process.env.NAME}}` le o ficheiro `.env` xunto a `bruno.json` e
despois o contorno propio de Navigator.

*Contornos...* lista os contornos da colección (`environments/NAME.bru`) e as variables de cada un. Unha variable
marcada como *Segredo* garda o seu valor no anel de claves do escritorio, nunca no ficheiro: o ficheiro só a nomea,
de xeito que unha colección pode compartirse sen os seus contrasinais nin tokens. Sen anel de claves, pon o valor
dun segredo no ficheiro `.env` co mesmo nome.

## Historial

Cada petición enviada gárdase co que recibiu. *Historial...* lístaas; o filtro deixa as liñas que conteñen o que se
escribe nel. `Enter` abre unha petición tal como se enviou, sen gardar, coa súa resposta á vista; `F3` mostra a
resposta; `Del` borra a entrada. *Limpar o historial*, na páxina *Arranque* de *Opcións > Configuración xeral*, baléirao en
cada arranque, como fai cos historiais propios de Navigator.

## Nos paneis

A columna *Método*, marcada en *Configurar columnas*, mostra o método de cada petición xunto ao seu nome. Un clic
dereito sobre un ficheiro `.bru` ofrece *Abrir no cliente API* e *Copiar como cURL*, a petición tal como está
escrita.

## Configuración

*Opcións > Configuración xeral > Cliente API* ten o tempo de espera, se se seguen as redireccións e se comproban os
certificados, o corpo de resposta máis grande que se le, cantas peticións garda o historial e se `Enter` sobre un
ficheiro `.bru` o abre aquí. O complemento necesita `httpx`; sen el non se envía nada, e a xanela da petición di
que cómpre instalar.
