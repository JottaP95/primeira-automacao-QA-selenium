from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Iniciando nosso primeiro teste automatizado...")

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com")
time.sleep(2)

#usuário
campo_usuario = driver.find_element(By.ID, "user-name")
campo_usuario.send_keys("standard_user")

#senha
campo_senha = driver.find_element(By.ID, "password")
campo_senha.send_keys("secret_sauce")
time.sleep(1)

#botão de login
botao_login = driver.find_element(By.ID, "login-button")
botao_login.click()
time.sleep(2)

try:
    elemento_titulo = driver.find_element(By.CLASS_NAME, "title")
    assert elemento_titulo.text == "Products", "O título da página não é 'Products'!"
    print("Teste PASSOU: Login realizado com sucesso e o título 'Products' foi encontrado.")

except Exception as e:
    print(f"Teste FALHOU: O elemento do título não foi encontrado. Erro: {e}")


driver.quit()

print("Teste finalizado.")