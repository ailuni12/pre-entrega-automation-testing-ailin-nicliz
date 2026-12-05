# Framework de Automatización QA

Framework de pruebas automatizadas para [SauceDemo](https://www.saucedemo.com/) y la API pública [JSONPlaceholder](https://jsonplaceholder.typicode.com/). Proyecto final del curso de Automatización QA de Talento Tech 2026.

## Objetivo

Automatizar flujos web con Selenium y pruebas de API con Requests, organizando la interacción de UI mediante Page Object Model (POM). Pytest ejecuta los casos y pytest-html genera reportes HTML.

## Tecnologías

- Python 3.11
- Pytest
- Selenium WebDriver y webdriver-manager
- Requests
- pytest-html
- Git y GitHub

## Estructura

```
.
├── pages/
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   ├── checkout_information_page.py
│   ├── checkout_overview_page.py
│   └── checkout_complete_page.py
├── tests/
│   ├── data/
│   │   ├── casos_login.json
│   │   └── lista_productos.json
│   ├── test_login.py
│   ├── test_inventario.py
│   ├── test_checkout.py
│   ├── test_api.py
│   └── test_captura.py
├── reports/              # Reportes, logs y capturas generados
├── conftest.py           # Fixtures del navegador y hook de screenshots
├── pytest.ini            # Configuración de logging de Pytest
├── requirements.txt
└── README.md
```
## Pruebas incluidas

### UI — SauceDemo
- Login válido e inválido, con casos parametrizados desde `tests/data/casos_login.json`.
- Verificación del catálogo y los productos esperados, definidos en `tests/data/lista_productos.json`.
- Agregado de productos al carrito y comprobación de su contenido.
- Flujo de compra completo hasta la pantalla de confirmación.
- Las pruebas usan fixtures de Pytest con un navegador nuevo por caso. Las interacciones de cada página están separadas en clases POM.

### API — JSONPlaceholder

En `tests/test_api.py` se prueban los métodos GET, POST y DELETE, además de un GET a un recurso inexistente. Se validan códigos HTTP y contenido JSON.

JSONPlaceholder es una API de demostración: las operaciones de creación y eliminación se simulan y no persisten los cambios.

### Screenshots y logging
Cuando falla una prueba de UI, `conftest.py` guarda una captura con fecha/hora y nombre del test en `reports/screenshots/`, y la adjunta al reporte HTML.

Pytest registra mensajes de ejecución en la consola y en `reports/pytest.log`, según `pytest.ini`.

## Instalación
Se requiere Python 3.11 y Google Chrome.
```
git clone https://github.com/ailuni12/entrega-final-automation-testing-ailin-nicliz.git
cd entrega-final-automation-testing-ailin-nicliz

python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```
## Ejecución
Ejecutar la suite habitual —sin el test demostrativo de fallo intencional— y crear un reporte HTML:
```
python -m pytest -v tests\test_login.py tests\test_inventario.py tests\test_checkout.py tests\test_api.py --html=reports\reporte_final.html --self-contained-html
```
Ejecutar solo las pruebas de API:
```
python -m pytest -v tests\test_api.py --html=reports\reporte_api.html --self-contained-html
```
### Demostración de captura
`tests/test_captura.py` provoca deliberadamente una aserción fallida para demostrar la captura automática. Al ejecutarlo, Pytest reportará un fallo intencional y terminará con código de salida distinto de cero:
```
python -m pytest -v tests\test_captura.py --html=reports\reporte_captura.html --self-contained-html
```
## Interpretación de resultados
Abre el archivo HTML generado en `reports/` para consultar el estado, duración y detalles de cada prueba. Las capturas asociadas a fallos se muestran como adjuntos del reporte y también se guardan en `reports/screenshots/`. El log de ejecución se encuentra en `reports/pytest.log`.

## Repositorio
https://github.com/ailuni12/entrega-final-automation-testing-ailin-nicliz

## Autora
Ailin Nicliz — Automatización QA, Talento Tech 2026.

