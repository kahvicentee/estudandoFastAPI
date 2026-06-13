from fastapi import FastAPI

app = FastAPI()

from auth_routes import auth_router
from order_routes import order_router

app.include_router(auth_router)
app.include_router(order_router)

# Para utilizar um framework você meio que programa dentro dele
# "Você não usa o framework dentro do seu programa, você cria o seu programa dentro da estrutura do framework"

# Padrão - REST APIs 
# GET => leitura/pegar
# POST => enviar/criar
# PUT/PATCH => alterar/editar
# DELETE => deletar

#OBS.: algumas APIs se limitam apenas a utilizar os dois primeiros métodos
# SQLALCHEMY => traduz os comandos que você está escrevendo em Python para comandos em SQL que são rodados no seu banco de dados