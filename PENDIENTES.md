# Pendientes

## Entorno para correr la app

- [ ] `ttkthemes` no funciona con Tk 9 (`version conflict for package "Tk": have 9.0.3, need 8.6`). Los Python de Homebrew y las versiones recientes de 3.12 ya traen Tk 9.
  - Opción A: usar Python 3.12 de [python.org](https://www.python.org/downloads/release/python-31210/), que trae Tk 8.6.
  - Opción B: reemplazar `ttkthemes` (ver punto 8 de Interfaz).
- [ ] `pillow==10.4.0` en `requirements.txt` no se instala en Python 3.14. Subir la versión o documentar que se necesita Python 3.12.
- [ ] Documentar en el README la versión de Python requerida.

## Bugs

- [ ] **`upload_text` deja el botón Exportar activo con datos vacíos o incompletos** (`main.py`). Al cancelar el diálogo, las listas se vacían pero el botón sigue activo; si falla un archivo a mitad de la carga, quedan solo los archivos anteriores. Se puede exportar un Excel vacío o incompleto.
- [ ] **`to_dms` trunca en vez de redondear** (`utils/bearing_and_distance.py`). Por ejemplo, 89°59.66' sale como `89°59'` en lugar de `90°00'`. Confirmar qué exige Mensuras antes de cambiarlo.

## Interfaz

Se probaron estos cambios y se revirtieron; queda pendiente decidir cuáles aplicar.

1. [ ] Dar más peso a las acciones principales (**Cargar txt**, **Exportar Tablas**) y mover **Instrucciones** y **Donaciones** a un menú "Ayuda" o a botones secundarios.
2. [ ] Mostrar en la ventana qué archivos se cargaron (etiqueta de estado) en lugar de solo un `messagebox`.
3. [ ] Agrupar los radio buttons en un `ttk.LabelFrame("Formato de origen")`. `radio_font` está definido en `styles.py` pero no se usa.
4. [ ] Quitar los tamaños fijos (`geometry`) y los `\n` escritos a mano; usar `wraplength`. Hay espacios de relleno al final de la línea `1-El archivo que genera el comando <<PM>>.`
5. [ ] Unificar espaciado y tipografía: un padding estándar y las fuentes del sistema (`TkDefaultFont`) en lugar de `Helvetica`.
6. [ ] Ventanas emergentes centradas y modales (`transient` + `grab_set`); cambiar el botón "ok : )" por "Cerrar".
7. [ ] Título de la ventana `"Iter Tabla Mensura"` en vez de `"ITM"`, e icono propio (`iconphoto`). Si se usa PyInstaller, incluir los assets con `--add-data`.
8. [ ] Reemplazar `ttkthemes` por el tema `clam` de ttk o por `sv-ttk`. Esto también resuelve el problema de Tk 9.

## Textos

- [ ] Errores en `popups/instructions.py`: "**Commando** PM", "**lar** coordenadas", "el **resultando**" (dos veces).
