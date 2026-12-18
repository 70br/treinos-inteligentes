 
from fastapi import FastAPI

from database import engine, Base
import models

Base.metadata.create_all(bind=engine)
# Criando a aplicação
app = FastAPI(
    title="Treinos Inteligentes",
    description="Plataforma de gestão de treinos para personal trainers e alunos",
    version="1.0.0"
)

# Rota inicial
@app.get("/")
def inicio():
    return {
        "mensagem": "Bem-vindo ao Treinos Inteligentes!",
        "status": "Sistema iniciado com sucesso"
    }

# Rota de saúde do sistema
@app.get("/health")
def verificar_saude():
    return {
        "status": "online"
    }
