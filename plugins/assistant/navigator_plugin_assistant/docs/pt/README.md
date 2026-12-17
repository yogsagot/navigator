# Assistente

O plugin assistente pede ao Claude, o modelo de IA da Anthropic, que explique arquivos, escreva um comando de shell
para o que você descrever e escreva mensagens de commit. Ele só envia algo quando você escolhe um dos seus comandos, e
diz o que envia antes do primeiro pedido de uma sessão.

Você precisa de uma chave de API da Anthropic, obtida no Claude Console (`console.anthropic.com`). Defina-a em
`Opções > Configurações > Assistente` com *Chave de API...*, ou na variável de ambiente `ANTHROPIC_API_KEY`. Se a
ferramenta de linha de comando da Anthropic estiver conectada (`ant auth login`), ela é usada quando nenhuma chave
está definida. Os pedidos são cobrados na conta da chave.

## Comandos

| Comando | Onde | O que faz |
|---|---|---|
| *Explicar este arquivo* | `Utilitários > Plugins > Assistente`, o menu de contexto de um arquivo (em *Plugins*) | Envia o arquivo sob o cursor e abre a explicação do Claude no visualizador: o que é o arquivo, como ele é montado, o que chama a atenção |
| *Resumir este arquivo* | O mesmo | A essência do arquivo em poucas frases e os seus pontos principais |
| *Comando a partir de descrição...* | `Utilitários > Plugins > Assistente` | Pergunta o que o comando deve fazer e coloca o comando que o Claude escreve na linha de comando, com uma nota dizendo o que ele faz. **Ele não é executado**: leia-o, altere-o se precisar e pressione `Enter` você mesmo |
| *Sugerir mensagem (Assistente)...* | A janela de Commit do plugin git, menu `Git` | Envia o que está preparado (`git diff --cached`) e coloca a mensagem que o Claude escreve na linha de mensagem. Edite-a antes de fazer o commit |

As respostas de *Explicar* e *Resumir* são páginas Markdown, guardadas no diretório de cache do Navigator, para que
você possa abri-las de novo pelo `Histórico de visualização`.

## O que é enviado

- *Explicar* e *Resumir*: o nome do arquivo e o seu texto. Sobre um arquivo maior que o limite nas configurações
  (256 KiB de início) é feita uma pergunta: você pode enviar a sua primeira parte ou nada. Arquivos binários não são
  enviados.
- *Comando a partir de descrição*: o que você digitou, o caminho do diretório do painel ativo, o nome do seu shell e
  do seu sistema operacional. Nenhum nome de arquivo e nenhum conteúdo de arquivo.
- *Sugerir mensagem*: as alterações preparadas, até o mesmo limite.

O primeiro pedido de cada sessão do Navigator pergunta antes de enviar, dizendo o que é enviado e o modelo. Nada é
enviado quando o Navigator inicia, quando um diretório é listado ou quando você visualiza um arquivo.

Quando o modelo se recusa a responder, você é avisado. Com Opus e Sonnet, o pedido leva o fallback do lado do
servidor da Anthropic: se um modelo se recusar por motivos de segurança, outro escolhido pela Anthropic responde em
seu lugar, dentro do mesmo pedido.

## Configurações

`Opções > Configurações > Assistente`:

| Configuração | O que faz |
|---|---|
| *Modelo* | Claude Opus 5.5 (o mais capaz, de início), Sonnet 5.5 (mais rápido, pela metade do preço) ou Haiku 5.5 (o mais rápido e mais barato) |
| *Esforço* | Quanto o modelo pensa antes de responder. *Médio* de início; *Alto* é mais lento e custa mais, *Baixo* é mais rápido |
| *Tamanho máximo enviado de um arquivo* | O limite, em KiB, acima do qual se pergunta sobre um arquivo |
| *Perguntar antes do primeiro pedido de uma sessão* | Desligado, nada é perguntado, a não ser que um arquivo seja grande demais |
| *Chave de API...* | Define a chave, guardada no chaveiro do desktop quando *Salvar no chaveiro* está marcado, senão em `navigator.ini` como texto simples. Uma chave vazia a remove. A linha ao lado diz de onde vem a chave em uso |
