"""
Configuração do banco de dados SQLAlchemy.
"""
import os
import streamlit as st
from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import QueuePool
from dotenv import load_dotenv

# Carrega variáveis de ambiente
load_dotenv()

def clean_string_for_url(text):
    """Limpa e codifica string para uso em URL."""
    if not text:
        return ""
    # Remove caracteres de controle e espaços extras
    cleaned = str(text).strip()
    # Codifica para URL
    import urllib.parse
    return urllib.parse.quote_plus(cleaned)

def get_database_url():
    """Obtém a URL do banco de dados com fallback para SQLite."""
    try:
        # Tenta obter do Streamlit secrets primeiro
        secrets = st.secrets.get("safs", {})
        if secrets:
            host = secrets.get("host", "localhost")
            port = secrets.get("port", "5432")
            database = secrets.get("database", "safs")
            user = secrets.get("user", "postgres")
            password = secrets.get("password", "")
            
            # Limpa e codifica todos os parâmetros para evitar problemas de caracteres especiais
            user_encoded = clean_string_for_url(user)
            password_encoded = clean_string_for_url(password)
            database_encoded = clean_string_for_url(database)
            host_encoded = clean_string_for_url(host)
            return f"postgresql://{user_encoded}:{password_encoded}@{host_encoded}:{port}/{database_encoded}"
    except Exception:
        pass
    
    # Fallback para variável de ambiente
    user_fallback = clean_string_for_url("abimael")
    password_fallback = clean_string_for_url("abi123!@#qwe")
    host_fallback = clean_string_for_url("pgpool1.ebserh")
    database_fallback = clean_string_for_url("safs")
    return os.getenv(
        "DATABASE_URL", 
        f"postgresql://{user_fallback}:{password_fallback}@{host_fallback}:5433/{database_fallback}"
    )

def test_database_connection(database_url):
    """Testa a conexão com o banco de dados."""
    try:
        from sqlalchemy import create_engine, text
        # Configuração adicional para lidar com problemas de codificação
        test_engine = create_engine(
            database_url, 
            pool_pre_ping=True,
            connect_args={
                "client_encoding": "utf8",
                "options": "-c client_encoding=utf8"
            }
        )
        with test_engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except UnicodeDecodeError as e:
        print(f"❌ Erro de codificação UTF-8: {e}")
        print("💡 Tentando corrigir a URL de conexão...")
        return False
    except Exception as e:
        print(f"❌ Erro na conexão com banco: {e}")
        return False

def get_working_database_url():
    """Obtém a URL do banco PostgreSQL."""
    postgres_url = get_database_url()
    if test_database_connection(postgres_url):
        print("Conectado ao PostgreSQL")
        return postgres_url
    else:
        raise Exception("❌ Não foi possível conectar ao PostgreSQL. Verifique as credenciais.")

# URL do banco de dados (com fallback automático)
DATABASE_URL = get_working_database_url()

# Configuração otimizada para PostgreSQL
engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=20,           # Aumentado para alta concorrência
    max_overflow=30,         # Mais conexões sob demanda
    pool_timeout=30,        # Timeout adequado
    pool_recycle=3600,      # Recicla conexões a cada hora
    echo=False,             # Mude para True para debug SQL
    pool_pre_ping=True,     # Testa conexão antes de usar
    connect_args={
        "options": "-c timezone=America/Fortaleza"  # Timezone do servidor
    }
)

# Configuração da sessão
SessionLocal = sessionmaker(
    bind=engine, 
    autoflush=False, 
    autocommit=False
)


def get_db():
    """
    Dependency para obter uma sessão do banco de dados.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def create_tables():
    """
    Cria todas as tabelas no banco de dados.
    """
    from app.models import Base, ensure_schema, status_solicitacao_enum, status_usuario_enum, perfil_usuario_enum
    # Garante schema e tipos ENUM no Postgres
    ensure_schema(engine)
    # Cria tipos ENUM caso não existam
    try:
        status_solicitacao_enum.create(bind=engine, checkfirst=True)
    except Exception:
        pass
    try:
        status_usuario_enum.create(bind=engine, checkfirst=True)
    except Exception:
        pass
    try:
        perfil_usuario_enum.create(bind=engine, checkfirst=True)
    except Exception:
        pass
    # Cria tabelas
    Base.metadata.create_all(bind=engine)


def drop_tables():
    """
    Remove todas as tabelas do banco de dados.
    """
    from app.models import Base
    Base.metadata.drop_all(bind=engine)


def optimize_postgresql_connection():
    """
    Otimiza a conexão PostgreSQL com configurações específicas.
    """
    if not DATABASE_URL.startswith("postgresql"):
        return
    
    try:
        db = SessionLocal()
        # Configurações de otimização para PostgreSQL
        db.execute(text("SET timezone = 'America/Fortaleza'"))
        db.execute(text("SET statement_timeout = '30s'"))
        db.execute(text("SET lock_timeout = '10s'"))
        db.commit()
        print("Configurações PostgreSQL otimizadas")
    except Exception as e:
        print(f"⚠️ Aviso: Não foi possível otimizar PostgreSQL: {e}")
    finally:
        db.close()


def create_indexes():
    """
    Cria índices otimizados para PostgreSQL.
    """
    if not DATABASE_URL.startswith("postgresql"):
        return
    
    try:
        engine_autocommit = create_engine(
            DATABASE_URL,
            poolclass=QueuePool,
            pool_size=5,
            max_overflow=10,
            pool_timeout=30,
            pool_recycle=3600,
            echo=False,
            pool_pre_ping=True,
            connect_args={
                "options": "-c timezone=America/Fortaleza"
            }
        )

        with engine_autocommit.connect() as conn:
            # Índices para o esquema transp
            indexes = [
                "CREATE INDEX IF NOT EXISTS idx_solicitacoes_status ON transp.solicitacoes(status)",
                "CREATE INDEX IF NOT EXISTS idx_solicitacoes_data ON transp.solicitacoes(data_embarque)",
                "CREATE INDEX IF NOT EXISTS idx_motoristas_cnh ON transp.motoristas(cnh_numero)",
                "CREATE INDEX IF NOT EXISTS idx_veiculos_placa ON transp.veiculos(placa)",
                "CREATE INDEX IF NOT EXISTS idx_hist_data ON transp.hist_transp(data)",
                "CREATE INDEX IF NOT EXISTS idx_hist_status ON transp.hist_transp(status)",
                "CREATE INDEX IF NOT EXISTS idx_hist_motorista ON transp.hist_transp(motorista)"
            ]

            for index_sql in indexes:
                try:
                    conn.execute(text(index_sql))
                    conn.commit()
                except Exception as e:
                    print(f"⚠️ Índice já existe ou erro: {e}")

        print("Índices PostgreSQL criados/verificados")

    except Exception as e:
        print(f"⚠️ Aviso: Não foi possível criar índices: {e}")
