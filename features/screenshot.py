
import allure


def tirar_screenshot(context, nome):

    imagem = context.driver.get_screenshot_as_png()

    allure.attach(
        imagem,
        name=nome,
        attachment_type=allure.attachment_type.PNG
    )
