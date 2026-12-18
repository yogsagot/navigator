# E-mail

O plugin mail abre arquivos de e-mail do jeito que o Navigator abre um zip: `Enter` num `.eml` (uma mensagem) ou num
`.mbox` (uma caixa de correio com muitas) entra nele. Veja o que há dentro com `F3`, e copie os anexos para o outro
painel com `F5`. Nada lá dentro pode ser alterado.

## O que há dentro

Um `.mbox` contém um diretório para cada mensagem, numerado na ordem em que as mensagens estão no arquivo, com a data e
o assunto: `12 2026-12-01 Fatura de novembro`. Um `.eml` contém os mesmos arquivos diretamente.

| Arquivo | O que é |
|---|---|
| `message.txt` | De quem é e para quem, a data e o assunto, depois o texto da mensagem |
| `message.html` | A versão HTML da mensagem, quando ela tem uma (o `F3` a mostra renderizada) |
| `message.eml` | A mensagem como está no arquivo, com todos os cabeçalhos |
| Cada anexo | Com o seu próprio nome. Dois anexos com o mesmo nome são numerados (`data (2).csv`); um sem nome se chama `attachment-N` |
| Uma mensagem encaminhada | Como `Subject.eml`, no qual o `Enter` por sua vez entra |

## Outros arquivos de e-mail

Um arquivo de e-mail sem uma dessas extensões — a `Inbox` do Thunderbird, um único arquivo de um Maildir — é aberto
com `Ctrl+PgDn` (`Arquivo > Compactados > Abrir compactado`) sobre ele.

Uma caixa de correio grande é lida uma vez, ao ser aberta, sob uma janela que o `Esc` interrompe.

## Configurações

`[plugin_mail] enter_opens_mail` em `navigator.ini` (ligado no início): desligado, o `Enter` num `.eml` ou `.mbox` o
abre como qualquer outro arquivo, no seu programa de e-mail; o `Ctrl+PgDn` continua entrando nele. Vale a partir da
próxima inicialização.
