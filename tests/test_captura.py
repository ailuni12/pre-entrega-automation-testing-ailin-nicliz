def test_captura_de_prueba(driver):
    driver.get("https://www.saucedemo.com/")
    assert False, "Fallo intencional para verificar la captura"