# Servicios

*Utilidades > Complementos > Servicios* lista los servicios del sistema y los controla, mediante systemd, OpenRC, runit o SysVinit.

![La ventana Servicios: siete unidades con su estado y si se inician al arrancar](shots/services.svg)

| Tecla | Qué hace |
|---|---|
| `Enter` | Mostrar los detalles de un servicio |
| `F3` | Mostrar su registro, y seguirlo |
| `F4` | Editar su configuración |
| `F5`, `F6`, `F7` | Iniciar, reiniciar, recargar |
| `F8`, `Del` | Detener, tras preguntar |
| `Ctrl+E`, `Ctrl+D` | Activar y desactivar el inicio al arrancar |
| `Ctrl+U` | Mostrar sus propios servicios |
| `Ctrl+A` | Mostrar unidades de todos los tipos |
| `Ctrl+S` | Filtrar la lista |
| `Ctrl+R` | Volver a leer la lista |

Cambiar un servicio del sistema suele requerir root, lo que se le ofrece.
