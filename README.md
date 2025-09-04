# Projeto de Automação de Testes - Sauce Demo

Este projeto contém scripts de automação de testes desenvolvidos em Python com a biblioteca Selenium para o site de e-commerce de demonstração [Sauce Demo](https://www.saucedemo.com).

O objetivo deste projeto é demonstrar minhas habilidades básicas em automação de testes web, incluindo a interação com elementos da página, verificação de resultados e estruturação de testes.

---

## Tecnologias Utilizadas

* **Linguagem:** Python
* **Automação:** Selenium
* **Navegador:** Chrome

---

## Casos de Teste Automatizados

Foram automatizados os seguintes cenários:

* **01logintest:** Login com credenciais válidas e verificação de sucesso.
* **02invalidlogintest:** Tentativa de login com senha inválida e verificação da mensagem de erro.
* **03login_addcart:** Adicionar um produto ao carrinho e verificar se o item está presente no carrinho.

---

## Como Executar o Projeto?

1.  **Clone o repositório:**
    `git clone https://github.com/JottaP95/primeira-automacao-QA-selenium.git`

2.  **Instale as dependências:**
    `pip install selenium`

3.  **Execute um dos arquivos de teste:**

    `python nome_do_arquivo_correspondente.py`

