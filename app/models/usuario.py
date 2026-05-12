from sqlalchemy import Column, Integer, String, Boolean, Enum
from app.database import Base
import enum

class NivelHierarquico(enum.Enum):
    noviço = "noviço"
    guardiao = "guardiao"
    sacerdote = "sacerdote"

class Usuario(Base):
    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    codinome = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    senha_hash = Column(String, nullable=False)
    nivel = Column(Enum(NivelHierarquico), default=NivelHierarquico.noviço)
    juramento = Column(Boolean, default=False)