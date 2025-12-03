# Desafio Backend - Webhook Service

Microserviço simples responsável por receber e listar mensagens via API REST.

## Tecnologias
* Python
* Flask

## Como Testar
Para validar a aplicação, executei o servidor localmente no VS Code. Utilizei a extensão **Thunder Client** para enviar requisições HTTP. Disparei um POST para a rota `/webhook` com um payload JSON e validei o retorno 200/201. Em seguida, executei um GET na rota `/mensagens` para confirmar que os dados foram persistidos na memória corretamente.

## Como rodar
1. Instale as dependências: `pip install -r requirements.txt`
2. Rode o servidor: `python app.py`