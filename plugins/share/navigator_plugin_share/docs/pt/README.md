# Compartilhamento web

O plugin share envia arquivos para um celular, um tablet ou outro computador na mesma rede, sem cabos, nuvem nem
aplicativos: o Navigator oferece os arquivos numa página web temporária, e o outro dispositivo a abre lendo um código
QR.

## Compartilhar

Selecione arquivos (e diretórios) e escolha `Utilitários > Plugins > Compartilhar na web...`, ou
*Compartilhar na rede...* no menu de clique direito (em *Plugins*). Abre-se uma janela com:

- um código QR: leia-o com a câmera do celular para abrir a página;
- o endereço, para digitar no navegador de outro computador (*Copiar endereço* o coloca na área de transferência);
- quantas vezes algo foi baixado, no título e ao lado do endereço.

A página lista o que está compartilhado: cada arquivo para baixar, cada diretório como um zip do que há nele e, quando
há mais de um, tudo junto num único zip. Feche a janela, ou pressione *Parar*, para encerrar o compartilhamento; ele
também termina quando o Navigator é fechado. Você pode continuar trabalhando no Navigator enquanto ele compartilha.

## O que é bom saber sobre segurança

- O endereço contém um código aleatório. Um dispositivo sem ele — ou com um código errado — recebe *not found* (não
  encontrado), e nada mais é oferecido: só o que você selecionou, nunca outros arquivos do computador. Um link dentro
  de um diretório compartilhado que leva para fora dele fica de fora do zip desse diretório.
- O compartilhamento é só na rede local e dura apenas enquanto sua janela está aberta.
- A página é HTTP simples, não HTTPS: qualquer pessoa na mesma rede que veja o endereço poderia baixar os arquivos.
  Use-o numa rede em que você confia (em casa, não no Wi-Fi de um café).
- Um firewall neste computador pode barrar os outros dispositivos: libere a porta mostrada no endereço, ou defina uma
  porta fixa (abaixo) e libere essa.

## Receber arquivos

Com `allow_upload` ligado, a página também tem *Send files here* (Envie arquivos aqui): os arquivos enviados do
celular vão para o diretório do painel, com os próprios nomes (numerados se o nome já existir), cada um não maior que
o limite. Desligado de início.

## Configurações

Em `navigator.ini`, em `[plugin_share]`:

| Configuração | O que faz |
|---|---|
| `allow_upload` | A página aceita arquivos enviados a ela (desligado de início) |
| `max_upload_mib` | O maior arquivo que pode ser enviado, em MiB (2048) |
| `address` | O endereço em que compartilhar; vazio, o endereço deste computador na rede local |
| `port` | A porta; 0 (de início), qualquer uma livre |

O código QR precisa do pacote Python `segno`; sem ele, a janela mostra só o endereço.
