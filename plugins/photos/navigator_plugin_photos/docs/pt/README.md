# Fotos

O plugin photos mostra nos painéis o que o EXIF de uma imagem diz, renomeia imagens pela data em que foram tiradas e
transforma muitas imagens de uma vez. Ele precisa do Pillow, a biblioteca de imagens do Python (`pip install Pillow`);
sem ele os comandos ficam acinzentados e dizem isso.

## Nos painéis

A caixa *Configurar colunas* (`Alt+K`) tem três colunas para a visão detalhada, desligadas de início:

| Coluna | O que mostra |
|---|---|
| *Tirada* | Quando a imagem foi tirada, como a câmera registrou |
| *Câmera* | A marca e o modelo da câmera |
| *Pixels* | A largura e a altura, do jeito que a imagem é vista (uma imagem que a câmera registrou como girada é mostrada girada) |

`Alt+B` (ordem) tem *por data da foto*: as imagens a partir da mais antiga, depois os arquivos que não dizem quando
foram tirados.

As imagens só são lidas enquanto uma dessas colunas estiver à vista ou o painel estiver ordenado por data da foto,
então o plugin não custa nada num diretório onde você não as usa. São lidas imagens JPEG, TIFF, PNG, WebP e (com os
plugins do Pillow para eles) HEIC e AVIF.

## Renomear por data da foto

Selecione as imagens e escolha `Utilitários > Plugins > Fotos (EXIF) > Renomear por data da foto...`, ou o mesmo item
no menu de clique direito de uma imagem (em *Plugins*). Isso abre a caixa Renomeação múltipla (`Alt+A`) com a data da
foto de cada imagem como sua hora e a máscara de nome `[Y]-[M]-[D]_[h][m][s]`, então `IMG_4021.jpg` vira
`2026-07-14_183302.jpg`. Tudo o que a caixa faz está lá: mudar a máscara (`[Y][M][D]_[C:3]`, `[N]_[Y]`...), ver
cada nome novo antes de qualquer coisa ser renomeada e desfazer a renomeação com `Ctrl+Z`. Uma imagem que não diz
quando foi tirada usa a hora do seu arquivo.

A máscara com que você começou aqui não fica guardada como a da própria caixa: o próximo `Alt+A` começa pela que você
usou ali por último.

## Transformar imagens

Selecione as imagens e escolha `Utilitários > Plugins > Fotos (EXIF) > Transformar imagens...`:

| Opção | O que faz |
|---|---|
| *Endireitar* | Gira cada imagem do jeito que a câmera registrou que estava sendo segurada, para que apareça do lado certo em qualquer lugar |
| *Reduzir* | Diminui uma imagem cujo lado maior passa do número de pixels dado; uma menor fica como está |
| *Remover metadados* | Deixa de fora o EXIF (câmera, ajustes, o lugar onde foi tirada) e o perfil de cor. Faça isso antes de compartilhar imagens |
| *Conservar datas dos arquivos* | Os arquivos novos mantêm as datas de modificação dos originais |
| *Formato de arquivo* | Salva como JPEG, PNG, WebP ou TIFF, ou cada um no seu próprio formato |
| *Qualidade* | Para JPEG e WebP: 95 mal se distingue do original, menor é menor |
| *Gravar* | Sobre os originais, ou como arquivos novos com o sufixo acrescentado ao nome (`photo_edited.jpg`) |

Salvar um JPEG de novo perde um pouco de qualidade a cada vez, seja o que for escolhido. Converter para outro formato
grava um arquivo novo (`photo.png`) e deixa o original. Cada imagem é gravada inteira ou não é gravada: uma que falha
é listada no final, e as outras são feitas.
