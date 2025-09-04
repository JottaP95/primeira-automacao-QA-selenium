from selenium import webdriver
from selenium.webdriver.common.by import By
import time


print("Iniciando o Teste 2: Tentativa de login com senha inválida...")

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com")

time.sleep(2) 

campo_usuario = driver.find_element(By.ID, "user-name")
campo_usuario.send_keys("standard_user")

campo_senha = driver.find_element(By.ID, "password")
campo_senha.send_keys("senha_errada")

time.sleep(1)

botao_login = driver.find_element(By.ID, "login-button")
botao_login.click()

time.sleep(2)

try:
    # Encontrar o elemento que contém a mensagem de erro usando seu XPath
    elemento_mensagem_erro = driver.find_element(By.XPATH, '//*[@data-test="error"]')
    
    # Obter o texto da mensagem de erro
    texto_da_mensagem = elemento_mensagem_erro.text
    
    # Texto esperado da mensagem de erro
    texto_esperado = "Epic sadface: Username and password do not match any user in this service"
    
    # Verificar se o texto da mensagem é exatamente o que esperamos
    assert texto_da_mensagem == texto_esperado
    
    print(f"Teste PASSOU: A mensagem de erro esperada foi exibida corretamente.")
    print(f"Mensagem encontrada: '{texto_da_mensagem}'")

except Exception as e:
    print(f"Teste FALHOU: A mensagem de erro não foi encontrada ou o texto está incorreto. Erro: {e}")

driver.quit()

print("Teste 2 finalizado.")