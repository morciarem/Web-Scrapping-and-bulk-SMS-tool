from selenium import webdriver
import random
import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import sqlite3
from selenium.common.exceptions import NoSuchElementException

# Open a file in append mode to write the scraped data
with open("mon_fichier.txt", "a") as file: # if the file is not created replace a with w
    # Iterate through page numbers from 1 to 130 (inclusive)
    for num_page in range(1, 131):
        # Construct the URL for the current page
        URL = "https://www.cct.tn/annuaire/?_page=" + str(num_page) + "&num=20&sort=post_title"

        # Initialize the Selenium WebDriver and navigate to the URL
        driver = webdriver.Chrome()
        driver.get(URL)
        wait = WebDriverWait(driver, 50)

        # Wait for the presence of the "Next" button on the page
        next = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "a.drts-bs-btn.drts-bs-btn-outline-secondary")))

        # Wait for the presence of all the listing elements on the page
        elements = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.dw-panel.drts-view-entity-container")))
        time.sleep(random.randint(1, 2))

        # Iterate through each listing element
        for element in elements:
            # Click on the element to open the details
            element_URL = element.find_element(By.CSS_SELECTOR, "div[data-name='entity_field_directory_photos']")
            element_URL.click()
            time.sleep(random.randint(1, 3))

            # Extract the name of the listing
            name_place = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-name='entity_field_post_title']")))
            name = name_place.find_element(By.TAG_NAME, "a").text

            # Extract the job or category of the listing
            try:
                job_place = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[data-name='entity_field_directory_category']")))
                job = job_place.find_element(By.TAG_NAME, "a").text
            except:
                job = "job_not_found"

            time.sleep(3)

            # Extract the phone number of the listing
            try:
                contact = driver.find_element(By.CSS_SELECTOR, "div[data-name='entity_field_field_phone']")
                phone = contact.find_element(By.TAG_NAME, "a")
                phone_number = phone.text

                # Write the name, job, and phone number to the file
                try:
                    file.write(f'"{name}" "{job}" "{phone_number}"\n')
                    print(name, job, phone_number)
                    time.sleep(random.randint(1, 3))
                    driver.back()
                except UnicodeEncodeError:
                    # Handle any Unicode encoding errors
                    name = name.encode('utf-8')
                    print(name, job, phone_number)
                    file.write(f'"{name}" "{job}" "{phone_number}"\n')
                    time.sleep(random.randint(1, 3))
                    driver.back()
            except NoSuchElementException:
                # Handle cases where the phone number is not found
                time.sleep(random.randint(1, 3))
                driver.back()

            # Add a random delay between processing each listing
            time.sleep(random.randint(1, 3))

        # Print the current page number and close the WebDriver
        print('page number: ', num_page)
        driver.close()
        time.sleep(random.randint(1, 3))
