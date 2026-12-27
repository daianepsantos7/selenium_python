
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
import time

class AutomacaoComercialPage:


    def __init__(self, driver):
        self.driver = driver


    def validar_pagina_automacao_comercial(self):

        pagina_principal = self.driver.find_element(By.CSS_SELECTOR, 'a[href="/somos-a-transire"]')

        return pagina_principal.is_displayed()
    

    def clicar_automacao_comercial(self):
        self.driver.find_element(By.XPATH, '(//a[@href="/automacao-comercial"])[1]').click()

        

    def validar_pagina_principal_automacao_comercial(self):
         pagina_principal = self.driver.find_element(By.XPATH, '(//img[@alt="Série E"])[1]')
         return pagina_principal.is_displayed()


   
   
   
   

   
   
