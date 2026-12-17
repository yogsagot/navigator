# Serviços

*Utilitários > Plugins > Serviços* lista os serviços do sistema e os controla, por meio do systemd, do OpenRC, do runit ou do
SysVinit.

![A janela Serviços: sete unidades com o estado e se iniciam no boot](shots/services.svg)

| Tecla | O que faz |
|---|---|
| `Enter` | Mostra os detalhes de um serviço |
| `F3` | Mostra o log dele, e o acompanha |
| `F4` | Edita a configuração dele |
| `F5`, `F6`, `F7` | Iniciar, reiniciar, recarregar |
| `F8`, `Del` | Parar, depois de perguntar |
| `Ctrl+E`, `Ctrl+D` | Habilitam e desabilitam o início no boot |
| `Ctrl+U` | Mostra os seus próprios serviços |
| `Ctrl+A` | Mostra unidades de todos os tipos |
| `Ctrl+S` | Filtra a lista |
| `Ctrl+R` | Lê a lista de novo |

Alterar um serviço do sistema geralmente exige root, o que é oferecido.
