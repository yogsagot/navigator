# Cofres

O plugin vaults abre cofres criptografados num painel: você informa a senha, e o painel mostra os arquivos de dentro,
descriptografados, para trabalhar como em qualquer diretório. Trancar o cofre o fecha de novo.

| Tipo | O que é um cofre | Requer |
|---|---|---|
| gocryptfs | Um diretório contendo `gocryptfs.conf` | `gocryptfs` e FUSE |
| CryFS | Um diretório contendo `cryfs.config` | `cryfs` e FUSE |
| VeraCrypt | Um arquivo de volume, `.hc` (ou o `.tc` do TrueCrypt) | `veracrypt`, e permissão para montar (ele a pede por meio do sudo) |

Um tipo cujo programa não está instalado diz o que instalar.

## Abertura

- `Enter` no `gocryptfs.conf` ou `cryfs.config` de um cofre, ou num volume VeraCrypt.
- `Disco > Plugins > Cofres criptografados > Abrir cofre...`: o cofre sob o cursor, ou o diretório de cofre em que o
  painel está.
- *Abrir cofre...* no menu de clique direito (em *Plugins*) de um cofre.

A senha é pedida numa caixa (de novo, se estava errada) e entregue à ferramenta de forma privada: nunca aparece numa
linha de comando que outros usuários poderiam ver. O cofre é aberto num diretório privado do Navigator, e o painel vai
para lá. Os cofres abertos são listados na caixa de `Alt+F1`/`Alt+F2`.

## Trancamento

`Disco > Plugins > Cofres criptografados > Trancar cofre` tranca o cofre em que o painel está (ou pergunta qual, quando
vários estão abertos), e *Trancar todos* tranca cada um deles. Cada painel dentro dele primeiro volta ao diretório onde
o cofre fica, para que nada o mantenha aberto; um cofre ainda ocupado por um momento é tentado de novo.

Quando o Navigator sai, os cofres que ele abriu são trancados. Um cofre deixado aberto por uma sessão que não terminou
normalmente é arrumado na próxima inicialização.

## Configurações

Em `navigator.ini`, em `[plugin_vaults]`:

| Configuração | O que faz |
|---|---|
| `enter_opens_vault` | `Enter` no arquivo de configuração ou no volume de um cofre abre o cofre (ligado de início); desligado, `Enter` o abre como qualquer arquivo |
| `lock_on_exit` | Tranca os cofres abertos quando o Navigator sai (ligado de início) |
