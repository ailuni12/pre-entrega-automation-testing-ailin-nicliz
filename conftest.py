import base64
import logging
import re
from datetime import datetime
from pathlib import Path

import pytest
import pytest_html
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


REPORTS_DIR = Path(__file__).resolve().parent / "reports"
SCREENSHOTS_DIR = REPORTS_DIR / "screenshots"
logger = logging.getLogger(__name__)


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--disable-notifications")
    options.add_argument("--disable-popup-blocking")

    options.add_experimental_option(
        "prefs",
        {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False,
        },
    )

    service = Service(ChromeDriverManager().install())
    browser = webdriver.Chrome(service=service, options=options)

    try:
        yield browser
    finally:
        browser.quit()


@pytest.fixture
def inventory_page(driver):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    return InventoryPage(driver)


def pytest_html_report_title(report):
    report.title = "Reporte de Automatización - SauceDemo"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when != "call" or not report.failed:
        return

    browser = item.funcargs.get("driver")
    if browser is None:
        logger.warning("No había navegador disponible para capturar %s", item.nodeid)
        return

    SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)

    test_name = re.sub(r"[^a-zA-Z0-9_-]", "_", item.nodeid)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_path = SCREENSHOTS_DIR / f"{timestamp}_{test_name}.png"

    if not browser.save_screenshot(str(screenshot_path)):
        logger.error("No se pudo guardar la captura de %s", item.nodeid)
        return

    image_base64 = base64.b64encode(screenshot_path.read_bytes()).decode("ascii")
    extras = getattr(report, "extras", [])
    extras.append(
        pytest_html.extras.png(image_base64, name=f"Fallo: {item.name}")
    )
    report.extras = extras