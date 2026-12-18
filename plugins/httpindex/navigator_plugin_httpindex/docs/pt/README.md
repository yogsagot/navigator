# Diretórios HTTP

O plugin Diretórios HTTP abre num painel a listagem de diretório de um servidor web: as páginas que o Apache, o nginx, o lighttpd, o Caddy ou o `python -m http.server` fazem de um diretório, como o espelho de uma distribuição, os downloads de um servidor de compilação ou a pasta compartilhada de um colega. Os seus arquivos são listados como os de um diretório. `F3` mostra um, `F5` copia arquivos para fora, para o outro painel, e `Enter` entra num diretório.

## Abrir um

- `Utilitários > Conexão > Diretório HTTP...`, ou *Diretório HTTP...* em *Conexão* na lista de `Alt+F1`/`Alt+F2`: digite o endereço, como `https://mirror.example.org/pub/`.
- Na linha de comando, ao iniciar: `nav https://mirror.example.org/pub/`.

`Alt+H` (Desconectar) o fecha, como faz com qualquer conexão.

## O que é mostrado

Os nomes vêm dos links da página: cada link para algo naquele diretório é uma entrada, e um que termina em `/` é um diretório. Links para outros lugares, os links de ordenação da página e o seu diretório pai ficam de fora. A hora e o tamanho são os que a página mostra. Muitos servidores arredondam o tamanho (`12K`), por isso os tamanhos do painel podem ser aproximados; o tamanho usado ao ver ou copiar é o exato do servidor.

`F3` lê um arquivo grande aos pedaços quando o servidor permite, por isso um arquivo grande abre de imediato. Caso contrário, o arquivo é baixado inteiro primeiro. Nada pode ser gravado: copiar para o painel, excluir, renomear e criar diretórios ficam esmaecidos.

## Senhas

Um servidor que pede senha precisa de um login no endereço: `https://ann@files.example.org/private/`. O Navigator pede então a senha, e *Salvar no chaveiro* a guarda no chaveiro da área de trabalho. Ela é enviada apenas a esse servidor, e não é repassada para onde quer que o servidor redirecione.

Prefira endereços `https://` para tudo o que precisa de senha: por `http://` a senha viaja sem criptografia.
