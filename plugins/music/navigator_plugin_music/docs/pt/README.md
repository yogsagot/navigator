# Música

O plugin music lê as tags das suas músicas – MP3, FLAC, Ogg, Opus, M4A e outros –, mostra-as nos painéis, renomeia
as músicas por elas e as edita.

## Nos painéis

A caixa *Configurar colunas* (`Alt+K`) tem, para a visão detalhada, *Artista*, *Álbum*, *Título*, *Faixa* (`3/12`) e
*Duração* (`3:45`), todas desligadas de início. `Alt+B` (ordem) tem *por álbum e faixa*: por artista do álbum, álbum,
disco e faixa, na ordem em que o álbum toca.

As músicas só são lidas enquanto uma dessas colunas estiver à vista ou o painel estiver ordenado por álbum, então um
diretório onde você não as usa não custa nada.

## Renomear por tags

Selecione músicas e escolha `Utilitários > Plugins > Tags de música > Renomear por tags...` (também em
`Arquivo > Ferramentas de renomeação`). Isso abre a caixa Renomeação múltipla (`Alt+A`) com as tags de cada música
como campos da máscara de nome, começando com `[F:track] - [F:title]`: `track01.mp3` vira `01 - Hells Bells.mp3`.
Mude a máscara como quiser:

| Campo | O que insere |
|---|---|
| `[F:artist]`, `[F:albumartist]` | O artista, o artista do álbum |
| `[F:album]`, `[F:title]`, `[F:genre]` | O álbum, o título da música, seu gênero |
| `[F:track]`, `[F:disc]` | O número da faixa, com dois dígitos (`03`); o número do disco |
| `[F:year]` | O ano |

Uma `/` numa tag (`AC/DC`) vira `_`, e uma música sem a tag deixa esse campo vazio. Tudo o que a caixa faz está lá: a
prévia de cada nome novo, as verificações e `Ctrl+Z`.

## Editar tags

`Utilitários > Plugins > Tags de música > Editar tags...`, ou *Música: editar tags...* no menu de clique direito de
uma música (em *Plugins*), mostra título, artista, álbum, artista do álbum, ano, faixa, disco e gênero. Com várias
músicas selecionadas, um campo mostra o que todas têm e fica vazio onde diferem: só os campos que você altera são
gravados, em cada música selecionada. Esvaziar um campo que todas tinham remove essa tag.

As músicas são gravadas numa thread separada, com uma caixa de progresso quando são muitas. `Arquivo > Desfazer`
(`Ctrl+Z`) devolve as tags antigas.

O plugin precisa do pacote Python `mutagen`; sem ele os comandos ficam acinzentados e dizem isso.
