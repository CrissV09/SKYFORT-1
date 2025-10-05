import os
from sqlalchemy import create_engine, Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker
from sqlalchemy_utils import database_exists, create_database
from dotenv import load_dotenv

# 1. Configuración y Conexión de la Base de Datos
# =========================================================
load_dotenv()

class Config:
    """Clase base de configuración."""
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///project.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

engine = create_engine(Config.SQLALCHEMY_DATABASE_URI)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 2. Definición de los Modelos (Tablas)
# =========================================================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    
    company_id = Column(Integer, ForeignKey("companies.id"))
    company = relationship("Company", back_populates="users")

class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False)
    
    users = relationship("User", back_populates="company")
    missions = relationship("Mission", back_populates="company")

class Mission(Base):
    __tablename__ = "missions"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    
    # Parámetros de la misión
    mass_kg = Column(Float, nullable=False)
    altitude_km = Column(Float, nullable=False)
    inclination_deg = Column(Float, nullable=False)
    lifetime_years = Column(Float, nullable=False)

    # Resultados del cálculo de sostenibilidad
    sustainability_score = Column(Float, nullable=False)
    collision_risk = Column(Float, nullable=False)
    debris_risk = Column(Float, nullable=False)
    
    # Campo para la recomendación del LLM (NUEVO)
    llm_recommendation = Column(String)  # Se usa String para almacenar el texto

    # Relación con la empresa
    company_id = Column(Integer, ForeignKey("companies.id"))
    company = relationship("Company", back_populates="missions")

# 3. Lógica para la Creación de la Base de Datos
# =========================================================

def create_db_and_tables():
    """
    Crea la base de datos si no existe y todas las tablas definidas
    en los modelos.
    """
    if not database_exists(engine.url):
        create_database(engine.url)
        print("Base de datos creada exitosamente.")
    else:
        print("La base de datos ya existe.")

    print("Creando tablas...")
    Base.metadata.create_all(bind=engine)
    print("Tablas creadas exitosamente.")

if __name__ == "__main__":
    create_db_and_tables()