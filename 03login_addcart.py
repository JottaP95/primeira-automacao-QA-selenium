from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Iniciando o Teste 3: Adicionar produto ao carrinho...")

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com")
driver.maximize_window()
time.sleep(1) 

#ETAPA DE LOGIN
try:
    campo_usuario = driver.find_element(By.ID, "user-name")
    campo_usuario.send_keys("standard_user")
    
    campo_senha = driver.find_element(By.ID, "password")
    campo_senha.send_keys("secret_sauce")
    
    botao_login = driver.find_element(By.ID, "login-button")
    botao_login.click()
    print("Login realizado com sucesso.")
except Exception as e:
    print(f"Erro durante o login. O teste não pode continuar. Erro: {e}")
    driver.quit()
    exit()

time.sleep(2)

# ETAPA DE ADICIONAR AO CARRINHO
try:
    # Encontrar o botão "Add to cart"
    botao_add_mochila = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")
    botao_add_mochila.click()
    print("Produto 'Sauce Labs Backpack' adicionado ao carrinho.")
    time.sleep(1)

    # Encontrar o ícone do carrinho
    icone_carrinho = driver.find_element(By.CLASS_NAME, "shopping_cart_link")
    icone_carrinho.click()
    print("Acessando a página do carrinho.")
    time.sleep(2)

except Exception as e:
    print(f"Erro ao adicionar o produto ou acessar o carrinho. O teste não pode continuar. Erro: {e}")
    driver.quit()
    exit()

# ETAPA DE VERIFICAÇÃO NO CARRINHO
try:
    
    item_no_carrinho = driver.find_element(By.CLASS_NAME, "inventory_item_name")
    
 
    assert item_no_carrinho.text == "Sauce Labs Backpack"
    
    print("Teste PASSOU: O produto 'Sauce Labs Backpack' foi encontrado com sucesso na página do carrinho.")

except Exception as e:
    print(f"Teste FALHOU: O produto não foi encontrado no carrinho ou o nome está incorreto. Erro: {e}")

driver.quit()

print("Teste 3 finalizado.")