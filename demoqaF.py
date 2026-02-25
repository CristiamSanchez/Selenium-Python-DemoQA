from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
from webdriver_manager.chrome import ChromeDriverManager
from datetime import datetime


def setup_driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.maximize_window()
    return driver


def fill_form(driver, wait):
    driver.get("https://demoqa.com/automation-practice-form")

    wait.until(EC.visibility_of_element_located((By.ID, "firstName"))).send_keys("Cristiam")
    driver.find_element(By.ID, "lastName").send_keys("Sanchez")
    driver.find_element(By.ID, "userEmail").send_keys("cristiam.sanchez@example.com")

    wait.until(EC.element_to_be_clickable((By.XPATH, "//label[text()='Male']"))).click()

    driver.find_element(By.ID, "userNumber").send_keys("1234567890")

    # Date of Birth
    dob = wait.until(EC.element_to_be_clickable((By.ID, "dateOfBirthInput")))
    dob.click()
    dob.send_keys(Keys.CONTROL, "a")
    dob.send_keys("02 May 1980")
    dob.send_keys(Keys.ENTER)
    dob.send_keys(Keys.ESCAPE)


    # Subjects
    subjects = wait.until(EC.element_to_be_clickable((By.ID, "subjectsInput")))
    subjects.send_keys("Maths")
    subjects.send_keys(Keys.ENTER)
    subjects.send_keys("Science")
    subjects.send_keys(Keys.ENTER)
    subjects.send_keys(Keys.ESCAPE)

    # Hobbies
    hobbies = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//label[text()='Sports']"))
    )
    hobbies.click()
    
    # Upload file
    driver.find_element(By.ID, "uploadPicture").send_keys(
        "C:/Users/cristian.sanchez/Pictures/Profile.png"
    )

    # Address
    driver.find_element(By.ID, "currentAddress").send_keys("Col Hato, Tegucigalpa, Honduras")

    # State
    state_container = wait.until(EC.element_to_be_clickable((By.ID, "state")))
    driver.execute_script("arguments[0].scrollIntoView({block:'center'});", state_container)
    state_container.click()
    state_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#state input")))
    state_input.send_keys("NCR")
    state_input.send_keys(Keys.ENTER)

    # City
    city_container = wait.until(EC.element_to_be_clickable((By.ID, "city")))
    city_container.click()
    city_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#city input")))
    city_input.send_keys("Delhi")
    city_input.send_keys(Keys.ENTER)

    take_screenshot(driver, "form_filled")


def submit_form(driver, wait):
    submit_btn = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
    submit_btn.click()


def validate_submission(driver, wait):
    modal_title = wait.until(
        EC.visibility_of_element_located((By.ID, "example-modal-sizes-title-lg"))
    )

    assert "Thanks for submitting the form" in modal_title.text

    take_screenshot(driver, "form_submitted")


def take_screenshot(driver, name):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    driver.save_screenshot(f"{name}_{timestamp}.png")


def main():
    driver = setup_driver()
    wait = WebDriverWait(driver, 10)

    try:
        fill_form(driver, wait)
        submit_form(driver, wait)
        validate_submission(driver, wait)
        print("Test completed successfully ✅")

    except Exception as e:
        print(f"Test failed ❌: {e}")
        take_screenshot(driver, "error")

    finally:
        driver.quit()


if __name__ == "__main__":
    main()