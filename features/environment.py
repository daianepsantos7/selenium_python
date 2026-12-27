
import os
from selenium import webdriver


PASTA_SCREENSHOTS = "reports/screenshots"


def before_all(context):
    os.makedirs(PASTA_SCREENSHOTS, exist_ok=True)

    # Limpa screenshots da execução anterior
    for arquivo in os.listdir(PASTA_SCREENSHOTS):
        caminho = os.path.join(PASTA_SCREENSHOTS, arquivo)

        if os.path.isfile(caminho):
            os.remove(caminho)

    context.numero_screenshot = 0


def before_scenario(context, scenario):
    context.driver = webdriver.Chrome()
    context.driver.maximize_window()


def after_step(context, step):
    context.numero_screenshot += 1

    if hasattr(context, "driver"):
        try:
            nome = f"step_{context.numero_screenshot:04d}.png"

            caminho = os.path.join(
                PASTA_SCREENSHOTS, nome
            )

            context.driver.save_screenshot(caminho)

        except Exception as erro:
            print(f"Erro ao capturar screenshot: {erro}")


def after_scenario(context, scenario):
    if hasattr(context, "driver"):
        context.driver.quit()
