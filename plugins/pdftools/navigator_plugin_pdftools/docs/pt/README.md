# Ferramentas PDF

As ferramentas PDF trabalham com os arquivos PDF selecionados no painel: os marcados, ou o que está sob o cursor. Ficam
em `Utilitários > Plugins > Ferramentas PDF`; *Girar páginas* e *Extrair páginas* também estão no menu de clique
direito de um PDF (em *Plugins*).

Cada arquivo novo vai para junto do original, no mesmo diretório, e um arquivo existente nunca é sobrescrito: um nome
já usado recebe um número, como em `merged (2).pdf`. A única exceção é *Girar páginas* com *Substituir o original*.
Um arquivo é gravado inteiro ou não é gravado, e uma operação longa mostra seu progresso e pode ser interrompida.

## Juntar

`Juntar...` põe as páginas dos PDFs selecionados (dois ou mais) uma após a outra em um arquivo novo. A caixa os lista
na ordem em que suas páginas vão se seguir: mova um com *Subir* e *Descer*, e dê um nome ao arquivo novo (`merged.pdf`
de início).

## Dividir em páginas

Cada página de cada PDF selecionado vira um arquivo próprio: `report.pdf` gera `report-001.pdf`, `report-002.pdf` e
assim por diante.

## Extrair páginas

Pergunta quais páginas e então as grava, na ordem escrita, em um arquivo novo nomeado a partir delas:
`report-p1-3,5.pdf`. As páginas são escritas como numa caixa de diálogo de impressão: `1-3, 5, 8-` são as páginas 1 a
3, a página 5 e da página 8 até o fim; `3,1` põe a página 3 antes da página 1.

## Girar páginas

Pergunta quais páginas (todas, de início) e em que sentido: 90 graus no sentido horário, 180 graus ou 90 graus no
sentido anti-horário. O resultado vai para `report-rotated.pdf` ou, com *Substituir o original*, por cima do próprio
arquivo.

## Criptografar e descriptografar

`Criptografar...` pede uma senha duas vezes e grava `report-encrypted.pdf`, que pede essa senha ao ser aberto. Usa
AES-256 quando o pacote Python `cryptography` está instalado; sem ele, usa-se o RC4, mais fraco, e você é avisado
disso.

`Descriptografar...` pede a senha dos PDFs criptografados selecionados e grava `report-decrypted.pdf` sem senha.

Um PDF que precisa de senha não pode ser juntado, dividido, ter páginas extraídas nem ser girado: descriptografe-o
primeiro.
