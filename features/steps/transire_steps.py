
from behave import given, when, then
from pages.transire_page import TransirePage
from pages.automacao_comercial_page import AutomacaoComercialPage
import time
from features.screenshot import tirar_screenshot

@given(u'que acesso a página principal da transire')
def step_impl(context):
     context.transire_page = TransirePage(context.driver)
     context.transire_page.abrir_pagina_principal()
     assert context.transire_page.validar_pagina_principal(), \
        "Não estou na página principal!"
     
     tirar_screenshot(context, "Acesso a pagina de login")


@when(u'pesquiso clico em somos transire e depois em quem somos')
def step_impl(context):
    context.transire_page = TransirePage(context.driver)
    context.transire_page.acesso_a_pagina_quem_somos()
    tirar_screenshot(context, "Selecionando a opção quem somos")
    


@then(u'devo visualizar os resultados da pesquisa')
def step_impl(context):
     context.transire_page = TransirePage(context.driver)
     assert context.transire_page.validar_pagina_quem_somos(), \
     "Não estou na página quem somos!"
 
     tirar_screenshot(context, "Acessando a pagina quem somos")



@when(u'clico em automação comercial')
def step_impl(context):
    context.automacao_comercial_page = AutomacaoComercialPage(context.driver)
    context.automacao_comercial_page.clicar_automacao_comercial()


@then(u'devo visualizar a pagina de automação comercial')
def step_impl(context):
    time.sleep(2)
    context.automacao_comercial_page = AutomacaoComercialPage(context.driver)
    assert context.automacao_comercial_page.validar_pagina_principal_automacao_comercial(), \
    "Não estou na página principal de automacao comercial!"
