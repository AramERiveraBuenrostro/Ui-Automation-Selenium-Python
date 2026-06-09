import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    # Configuración del navegador (Chrome)
    options = webdriver.ChromeOptions()
    # options.add_argument("--headless") # Descomenta esta línea si no quieres que se abra la ventana visual
    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5) # Espera implícita de respaldo
    
    yield driver
    
    # Cerrar el navegador al terminar la prueba
    driver.quit()

def test_successful_login(driver):
    # 1. Navegar a la página de inicio de sesión
    driver.get("https://practicetestautomation.com/practice-test-login/")
    
    # 2. Localizar los elementos del formulario usando selectores estables (IDs y Names)
    username_input = driver.find_element(By.ID, "username")
    password_input = driver.find_element(By.NAME, "password")
    submit_button = driver.find_element(By.ID, "submit")
    
    # 3. Interactuar con los elementos (Escribir credenciales y dar clic)
    username_input.send_keys("student")
    password_input.send_keys("Password123")
    submit_button.click()
    
    # 4. Espera explícita para asegurar que la nueva página cargue correctamente (Buena práctica de QA)
    WebDriverWait(driver, 10).until(
        EC.url_contains("practicetestautomation.com/logged-in-successfully/")
    )
    
    # 5. Aserciones (Las validaciones reales que determinan si la prueba pasa o falla)
    actual_url = driver.current_url
    expected_url = "https://practicetestautomation.com/logged-in-successfully/"
    assert actual_url == expected_url, f"Error: Se esperaba {expected_url} pero se obtuvo {actual_url}"
    
    # Validar que el mensaje de éxito esté presente en la pantalla
    success_message = driver.find_element(By.TAG_NAME, "h1").text
    assert "Logged In Successfully" in success_message