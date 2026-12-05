# chip555-web

Página de [Chip555](https://github.com/ChuchuTEA/Chip555), publicada con GitHub Pages.
HTML y CSS estáticos, sin framework ni dependencias externas.

- `index.html` (español) y `en/index.html` (inglés) se generan con `python build.py`.
  Para cambiar un texto, edita `T["es"]` / `T["en"]` en `build.py` y vuelve a correrlo.
- `assets/style.css`: estilos. `assets/fonts/`: Archivo y Barlow (SIL OFL 1.1, licencias al lado).
- `assets/img/`: GIFs y capturas, copiados de `Chip555/docs` y de un informe real.

Probar localmente: `python -m http.server` y abrir http://localhost:8000.
