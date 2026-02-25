import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.keys import Keys


# Inicializar driver
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)
driver.maximize_window()

# Espera explícita
wait = WebDriverWait(driver, 10)

# Abrir página
driver.get("https://demoqa.com/automation-practice-form")

# Esperar campo first name
first_name = wait.until(
    EC.visibility_of_element_located((By.ID, "firstName"))
)
first_name.send_keys("John")

last_name = wait.until(
    EC.visibility_of_element_located((By.ID, "lastName"))   
)
last_name.send_keys("Doe")
# Esperar campo email
email = wait.until(
    EC.visibility_of_element_located((By.ID, "userEmail"))
)   
email.send_keys("john.doe@example.com")

#//input[@id='gender-radio-1']
gender_radio = wait.until(
    EC.element_to_be_clickable((By.ID, "gender-radio-1"))
)
gender_radio.click()
# Esperar campo mobile
mobile = wait.until(
    EC.visibility_of_element_located((By.ID, "userNumber"))
) 
mobile.send_keys("1234567890")
# date of birth
date_of_birth = wait.until(
    EC.element_to_be_clickable((By.ID, "dateOfBirthInput"))
)
date_of_birth.click()
date_of_birth_input = wait.until(
    EC.visibility_of_element_located((By.ID, "dateOfBirthInput"))
)
date_of_birth_input.send_keys("02 May 1980")
date_of_birth_input.send_keys("\n")  # Presionar Enter para cerrar el selector

# subjects
subjects = wait.until(
    EC.visibility_of_element_located((By.ID, "subjectsInput"))
)
subjects.send_keys("Maths")
subjects.send_keys(Keys.ENTER)   # selecciona "Maths"
subjects.send_keys(Keys.ESCAPE)  # cierra el dropdown (super importante en DemoQA)
# hobbies
hobbies = wait.until(
    EC.element_to_be_clickable((By.XPATH, "//label[text()='Sports']"))
)
hobbies.click()
#picture
picture = wait.until(
    EC.presence_of_element_located((By.ID, "uploadPicture"))
)

picture.send_keys("C:/Users/cristian.sanchez/Pictures/Profile.png")
# current address
current_address = wait.until(
    EC.visibility_of_element_located((By.ID, "currentAddress"))
)
current_address.send_keys("123 Main St, Anytown")
# state
state = wait.until(
    EC.element_to_be_clickable((By.ID, "react-select-3-input"))
)
state.send_keys("NCR")
state.send_keys("\n")  # Presionar Enter para seleccionar
# city
city = wait.until(
    EC.element_to_be_clickable((By.ID, "react-select-4-input"))
)
city.send_keys("Delhi")
city.send_keys("\n")  # Presionar Enter para seleccionar
# submit button
submit_button = wait.until(
    EC.element_to_be_clickable((By.ID, "submit"))
)

# 📸 Captura antes del clic
driver.save_screenshot("form_filled.png")

# Enviar formulario
submit_button.click()
# Esperar que aparezca el modal de confirmación
wait.until(
    EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg"))
)
# 📸 Captura después del envío
driver.save_screenshot("form_submitted.png")
time.sleep(2)
