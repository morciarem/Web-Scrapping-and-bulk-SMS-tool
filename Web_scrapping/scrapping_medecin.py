from selenium import webdriver
import random
import time
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



# Define the URL for the website to be scraped
URL = "http://197.13.14.115:90/?ville=Toute%20la%20Tunisie"

# Initialize the Selenium WebDriver and navigate to the URL
driver = webdriver.Chrome()
driver.get(URL)
wait = WebDriverWait(driver, 30)


# Open a file in write mode to save the scraped data
with open("medecin.txt", "w") as file:
    # Wait for the presence of the current page number element
    current_page = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "b.dxp-num.dxp-current")))
    
    # Loop until the current page number is '2689'
    while current_page.text != '2689':
        # Wait for the presence of all the data rows on the page
        lines = wait.until(EC.presence_of_all_elements_located((By.CSS_SELECTOR, "tr.dxgvDataRow_MetropolisBlue")))
        
        # Iterate through each data row
        for line in lines:
            # Find all the columns in the current row
            colones = line.find_elements(By.CSS_SELECTOR, "td.dxgv")
            # Iterate through each column and write the text to the file
            for colone in colones:
                try:
                    text = colone.text
                    print(text)
                    file.write(f'"{text}" ')
                except UnicodeEncodeError:
                    # Handle any Unicode encoding errors
                    file.write(" ")
            
            # Add a newline after each row
            file.write("\n")
            
            # Add a random delay between processing each row
            time.sleep(random.randint(1, 2))
        
        # Find the "Next" button and click it
        next_page = current_page.find_element(By.XPATH, 'following-sibling::a[1]')
        next_page.click()
        
        # Wait for 2 seconds to allow the page to load
        time.sleep(2)
        
        # Update the current page number
        current_page = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "b.dxp-num.dxp-current")))
