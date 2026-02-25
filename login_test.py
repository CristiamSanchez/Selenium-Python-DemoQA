import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


# Inicializar driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()

# Espera explícita
wait = WebDriverWait(driver, 10)

# Abrir página
driver.get("https://www.saucedemo.com")

# Esperar campo username
username = wait.until(
    EC.visibility_of_element_located((By.ID, "user-name"))
)

password = wait.until(
    EC.visibility_of_element_located((By.ID, "password"))
)

# Ingresar credenciales
username.send_keys("standard_user")
password.send_keys("secret_sauce")

# Esperar que el botón sea clickeable
login_button = wait.until(
    EC.element_to_be_clickable((By.ID, "login-button"))
)

# 📸 Captura antes del clic
driver.save_screenshot("before_login.png")

# Pequeña pausa visual opcional
time.sleep(2)

# Hacer clic
login_button.click()

# Esperar que cargue página de inventario
wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list"))
)

# 📸 Captura después del login
driver.save_screenshot("after_login.png")

time.sleep(2)

driver.quit()