
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.webdriver.common.keys import Keys

class TransirePage:


    def __init__(self, driver):
        self.driver = driver

    def abrir_pagina_principal(self):
        self.driver.get("https://www.transire.com/")
        time.sleep(2)
        

    def validar_pagina_principal(self):

        pagina_principal = self.driver.find_element(By.CSS_SELECTOR, 'a[href="/somos-a-transire"]')
        return pagina_principal.is_displayed()
    

    def acesso_a_pagina_quem_somos(self):
        time.sleep(1)
        self.driver.find_element(By.CSS_SELECTOR, 'a[href="/somos-a-transire"]').click()
        time.sleep(1)
        self.driver.find_element(By.XPATH, '//h4[text()="Quem somos"]').click()


    def validar_pagina_quem_somos(self):
         time.sleep(1)
         pagina_principal_quem_somos = self.driver.find_element(By.CSS_SELECTOR, 'div[class="sc-fbed2ba-1 cUxLJm"]')

         time.sleep(2)

         self.driver.find_element(By.CSS_SELECTOR, 'button[class="sc-b4b4bf4b-1 hJJeOE"]').click()
         time.sleep(2)
         return pagina_principal_quem_somos.is_displayed()    

