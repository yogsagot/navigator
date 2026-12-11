# Cliente API

![Uma requisição no cliente API: o método e a URL, o ambiente, as páginas da requisição e o JSON que voltou](shots/api-request.svg)

O cliente API envia requisições HTTP e mostra o que volta, como fazem o Postman e o Bruno. Ele guarda as
requisições do jeito do Bruno: uma **coleção** é uma pasta com um arquivo `bruno.json`, e cada requisição é nela um
arquivo de texto `.bru`, de modo que uma coleção pode ser percorrida em um painel, mantida no git e aberta também no
Bruno.

`Enter` sobre um arquivo `.bru` abre a requisição na sua janela. *Utilitários > Plugins > Cliente API* tem o resto:

| Item | O que faz |
|---|---|
| *Nova requisição...* | Uma requisição no diretório do painel, com o nome dado em uma caixa. Um diretório que não está em nenhuma coleção vira uma |
| *Importar cURL...* | Um comando `curl`, colado, aberto como nova requisição |
| *Importar Postman...* | Uma coleção do Postman (v2.1) transformada em coleção em uma nova pasta do diretório do painel |
| *Importar OpenAPI...* | Um documento OpenAPI 3 (JSON ou YAML) transformado em coleção: uma requisição para cada operação, uma pasta para cada tag, um ambiente para cada servidor |
| *Ambientes...* | Os ambientes da coleção em que o painel está |
| *Histórico...* | O que foi enviado, o mais recente primeiro |

## A janela da requisição

A linha de cima tem o método, a URL e *Enviar*; a linha abaixo dela, o **ambiente** de onde são preenchidas as
`{{variables}}` da requisição. Abaixo delas ficam as páginas da requisição:

- *Parâmetros*: a query. Ela acompanha a URL, e a URL a acompanha.
- *Cabeçalhos*: os cabeçalhos próprios da requisição. Os das suas pastas e da coleção (`folder.bru`,
  `collection.bru`) são acrescentados no envio, prevalecendo os da própria requisição.
- *Corpo*: o seu tipo -- nenhum, JSON, texto, XML, um formulário codificado como URL ou um formulário multipart --
  e o seu texto, no editor, ou os seus campos. Um campo multipart cujo valor é `@file(path)` envia esse arquivo.
- *Autenticação*: nenhuma, *inherit* (a da pasta ou a da coleção), Basic, Bearer, uma chave de API em um cabeçalho
  ou na query, ou as client credentials do OAuth2, cujo token é obtido uma vez e mantido até expirar.
- *Variáveis*: as variáveis próprias da requisição.

Em uma página de linhas, `Ins` acrescenta uma, `Enter` a edita, `Del` a apaga e `Space` alterna entre enviada e
mantida mas não enviada, como fazem os botões ao lado da lista.

Abaixo das páginas fica o que voltou: o status, o tempo que levou e o tamanho, depois o corpo -- o JSON indentado e
colorido, Markdown e HTML mostrados como o `F3` os mostra -- e os cabeçalhos. Uma variável que nada define aparece
ao lado do ambiente e é enviada como está escrita.

| Tecla | O que faz |
|---|---|
| `Ctrl+Enter` | Envia a requisição. *Requisição > Parar* a interrompe |
| `F2` | Salva a requisição no seu arquivo `.bru`. Uma requisição nunca salva pede um nome |
| `F3` | O corpo da resposta em uma janela do visualizador |
| `Shift+F3` | Um corpo JSON como a árvore de dados do `F3` |
| `Shift+F2` | Salva o corpo da resposta em um arquivo |

*Requisição > Copiar como cURL* coloca a requisição na área de transferência como um comando `curl`, com as
variáveis preenchidas e a autenticação acrescentada. Ao salvar, é mantido o que a janela não mostra: uma coleção
criada no Bruno conserva os seus scripts e testes, que o cliente API não executa.

## Variáveis e ambientes

`{{name}}` na URL, em um cabeçalho, em um campo ou no corpo é preenchido no envio, a partir do primeiro destes
lugares que o define: as variáveis próprias da requisição, as das suas pastas (a mais próxima primeiro), o ambiente
escolhido e, por fim, as da própria coleção. `{{process.env.NAME}}` lê o arquivo `.env` ao lado de `bruno.json` e
depois o ambiente do próprio Navigator.

*Ambientes...* lista os ambientes da coleção (`environments/NAME.bru`) e as variáveis de cada um. Uma variável
marcada como *Segredo* guarda o seu valor no chaveiro da área de trabalho, nunca no arquivo: o arquivo só a nomeia,
de modo que uma coleção pode ser compartilhada sem as suas senhas e tokens. Sem chaveiro, coloque o valor de um
segredo no arquivo `.env` com o mesmo nome.

## Histórico

Cada requisição enviada é guardada com o que recebeu de volta. *Histórico...* as lista; o filtro mantém as linhas
que contêm o que for digitado nele. `Enter` abre uma requisição como foi enviada, não salva, com a sua resposta à
vista; `F3` mostra a resposta; `Del` apaga o item. *Limpar histórico*, na página *Inicialização* de *Opções >
Configurações*, o esvazia a cada início, como faz com os históricos do próprio Navigator.

## Nos painéis

A coluna *Método*, marcada em *Configurar colunas*, mostra o método de cada requisição ao lado do nome. Um clique
direito em um arquivo `.bru` oferece *Abrir no cliente API* e *Copiar como cURL*, a requisição como está escrita.

## Configurações

*Opções > Configurações > Cliente API* tem o tempo limite, se os redirecionamentos são seguidos e os certificados
verificados, o maior corpo de resposta lido, quantas requisições o histórico guarda e se `Enter` sobre um arquivo
`.bru` o abre aqui. O plugin precisa do `httpx`; sem ele nada é enviado, e a janela da requisição diz o que
instalar.
