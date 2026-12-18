from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Endereço do nosso banco de dados
DATABASE_URL = "sqlite:///./treinos.db"

# Criando a conexão
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Criando as sessões
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False
)

# Classe base das tabelas
class Base(DeclarativeBase):
    pass