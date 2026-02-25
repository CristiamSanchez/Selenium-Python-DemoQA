# Proyecto QA con Selenium + Python

Automatizaciones de pruebas web usando Selenium WebDriver en Python.

## Estructura del proyecto

- `demoqa.py`: automatiza el llenado y envío del formulario de DemoQA.
- `demoqaF.py`: versión modular del flujo DemoQA (setup, llenado, envío, validación y screenshots).
- `login_test.py`: prueba de login en SauceDemo con capturas antes y después.
- `generate_qr.py`: genera un código QR estático de una URL.
- `__pycache__/`: archivos temporales de Python.

## Requisitos

- Python 3.9+
- Google Chrome instalado
- Dependencias Python:
  - `selenium`
  - `webdriver-manager`
  - `qrcode`
  - `pillow` (requerido por `qrcode` para imágenes)

## Instalación

```bash
pip install selenium webdriver-manager qrcode pillow
```

## Ejecución

```bash
python login_test.py
python demoqa.py
python demoqaF.py
python generate_qr.py
```

## Salidas esperadas

- Capturas de pantalla de pruebas:
  - `before_login.png`
  - `after_login.png`
  - `form_filled.png`
  - `form_submitted.png`
  - capturas con timestamp en `demoqaF.py`
- Archivo QR:
  - `cv_qr_estatico.png`

## Notas

- Las rutas de archivos locales (ej. imagen para upload) están configuradas con ruta absoluta; si cambian de equipo, actualizar esas rutas.
- Si DemoQA cambia su HTML, algunos selectores pueden requerir ajuste.