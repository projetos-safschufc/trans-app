"""
Modelos SQLAlchemy para o schema "transp" do sistema de transporte.
"""
from datetime import datetime, date, time
from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean,
    Date,
    Time,
    Text,
    TIMESTAMP,
    ForeignKey,
    CheckConstraint,
    Index,
    text,
)
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy.dialects.postgresql import ENUM


Base = declarative_base()


# Enums Postgres
status_solicitacao_enum = ENUM(
    "aguardando",
    "em andamento",
    "pendente",
    "concluído",
    "recusado",
    name="status_solicitacao",
    create_type=True,
)

status_usuario_enum = ENUM(
    "ativo",
    "inativo",
    "suspenso",
    name="status_usuario",
    create_type=True,
)

perfil_usuario_enum = ENUM(
    "admin",
    "user",
    name="perfil_usuario",
    create_type=True,
)


def ensure_schema(engine) -> None:
    """Garante a existência do schema transp."""
    with engine.connect() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS transp"))
        conn.commit()


class Setor(Base):
    __tablename__ = "setores"
    __table_args__ = {"schema": "transp"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    setor_controle = Column(String(255), nullable=False)
    email_st = Column(String(255))
    ativo = Column(Boolean, nullable=False, server_default=text("true"))
    data_criacao = Column(TIMESTAMP, nullable=False, server_default=text("now()"))
    data_atualizacao = Column(TIMESTAMP, nullable=False, server_default=text("now()"))

    solicitacoes = relationship("Solicitacao", back_populates="setor")


class Local(Base):
    __tablename__ = "locais"
    __table_args__ = {"schema": "transp"}

    id_local = Column(Integer, primary_key=True, autoincrement=True)
    hospital = Column(String(100), nullable=False)
    nome = Column(String(100), nullable=False)
    endereco = Column(String(200))
    telefone = Column(String(20))
    observacoes = Column(Text)
    ativo = Column(Boolean, nullable=False, server_default=text("true"))
    criado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))
    atualizado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))

    solicitacoes_partida = relationship(
        "Solicitacao", back_populates="local_partida", foreign_keys="Solicitacao.id_local_partida"
    )
    solicitacoes_destino = relationship(
        "Solicitacao", back_populates="local_destino", foreign_keys="Solicitacao.id_local_destino"
    )


class UsuarioTransp(Base):
    __tablename__ = "usuarios_transp"
    __table_args__ = {"schema": "transp"}

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(100), nullable=False, unique=True)
    senha_hash = Column(String(255), nullable=False)
    fone = Column(String(20), nullable=True)
    status = Column(status_usuario_enum, nullable=False, server_default="ativo")
    perfil = Column(perfil_usuario_enum, nullable=False, server_default="user")
    ultimo_login = Column(TIMESTAMP)
    data_criacao = Column(TIMESTAMP, nullable=False, server_default=text("now()"))
    data_atualizacao = Column(TIMESTAMP, nullable=False, server_default=text("now()"))

    motorista = relationship("Motorista", back_populates="usuario", uselist=False)
    solicitacoes = relationship("Solicitacao", back_populates="usuario")


class Motorista(Base):
    __tablename__ = "motoristas"
    __table_args__ = {"schema": "transp"}

    id_motorista = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    cnh_categoria = Column(String(5))
    cnh_numero = Column(String(20), unique=True)
    validade_cnh = Column(Date)
    telefone = Column(String(20))
    disponibilidade = Column(String(20))
    id_usuario = Column(Integer, ForeignKey("transp.usuarios_transp.id"), unique=True)
    ativo = Column(Boolean, nullable=False, server_default=text("true"))
    criado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))
    atualizado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))

    usuario = relationship("UsuarioTransp", back_populates="motorista")
    solicitacoes = relationship("Solicitacao", back_populates="motorista")


class Veiculo(Base):
    __tablename__ = "veiculos"
    __table_args__ = {"schema": "transp"}

    id_veiculo = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(50), nullable=False)
    placa = Column(String(10), nullable=False, unique=True)
    quilometragem_atual = Column(Integer)
    capacidade_passageiros = Column(Integer)
    tipo_veiculo = Column(String(30))
    proxima_revisao = Column(Date)
    ativo = Column(Boolean, nullable=False, server_default=text("true"))
    observacoes = Column(Text)
    criado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))
    atualizado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))

    solicitacoes = relationship("Solicitacao", back_populates="veiculo")


class SolicitationPriority:
    """Apenas para padronização de valores de prioridade (livre)."""


class Solicitacao(Base):
    __tablename__ = "solicitacoes"
    __table_args__ = (
        Index("idx_solicitacoes_status", "status"),
        Index("idx_solicitacoes_data", "data_embarque"),
        {"schema": "transp"},
    )

    id_solicitacao = Column(Integer, primary_key=True, autoincrement=True)
    id_setor = Column(Integer, ForeignKey("transp.setores.id"), nullable=False)
    tipo_transporte = Column(String(30), nullable=False)
    passageiro = Column(String(100), nullable=False)
    telefone = Column(String(20))
    qtd_pessoas = Column(Integer)
    id_local_partida = Column(Integer, ForeignKey("transp.locais.id_local"))
    id_local_destino = Column(Integer, ForeignKey("transp.locais.id_local"))
    nome_local_destino_livre = Column(String(200))
    data_embarque = Column(Date, nullable=False)
    hora_embarque = Column(Time, nullable=False)
    hora_retorno = Column(Time)
    descricao = Column(Text)
    prioridade = Column(String(10))
    status = Column(status_solicitacao_enum, nullable=False, server_default="aguardando")
    id_usuario = Column(Integer, ForeignKey("transp.usuarios_transp.id"), nullable=False)
    id_veiculo = Column(Integer, ForeignKey("transp.veiculos.id_veiculo"))
    id_motorista = Column(Integer, ForeignKey("transp.motoristas.id_motorista"))
    observacoes_admin = Column(Text)
    criado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))
    atualizado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))

    setor = relationship("Setor", back_populates="solicitacoes")
    local_partida = relationship("Local", foreign_keys=[id_local_partida], back_populates="solicitacoes_partida")
    local_destino = relationship("Local", foreign_keys=[id_local_destino], back_populates="solicitacoes_destino")
    usuario = relationship("UsuarioTransp", back_populates="solicitacoes")
    veiculo = relationship("Veiculo", back_populates="solicitacoes")
    motorista = relationship("Motorista", back_populates="solicitacoes")
    status_logs = relationship("StatusLog", back_populates="solicitacao")


class HistoricoTransp(Base):
    __tablename__ = "hist_transp"
    __table_args__ = (
        CheckConstraint(
            "prioridade IN ('BAIXA','MÉDIA','ALTA','URGENTE')",
            name="ck_hist_prioridade",
        ),
        CheckConstraint(
            "status IN ('PENDENTE DE ACEITE','AGUARDANDO','EM_ANDAMENTO','CONCLUÍDO','CANCELADO')",
            name="ck_hist_status",
        ),
        Index("idx_hist_data", "data"),
        Index("idx_hist_status", "status"),
        Index("idx_hist_motorista", "motorista"),
        {"schema": "transp"},
    )

    id_hist = Column(Integer, primary_key=True, autoincrement=True)
    id_solicitacao_origem = Column(Integer, ForeignKey("transp.solicitacoes.id_solicitacao"), nullable=False)
    data = Column(Date, nullable=False)
    hora_saida = Column(Time, nullable=False)
    hora_retorno = Column(Time)
    setor = Column(String(100), nullable=False)
    destino = Column(String(150), nullable=False)
    prioridade = Column(String(20), nullable=False)
    tipo_transporte = Column(String(50), nullable=False)
    observacao = Column(Text)
    veiculo = Column(String(100), nullable=False)
    placa = Column(String(15), nullable=False)
    motorista = Column(String(100), nullable=False)
    status = Column(String(20), nullable=False)
    criado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))
    atualizado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))


class StatusLog(Base):
    __tablename__ = "status_logs"
    __table_args__ = {"schema": "transp"}

    id_log = Column(Integer, primary_key=True, autoincrement=True)
    id_solicitacao = Column(Integer, ForeignKey("transp.solicitacoes.id_solicitacao"), nullable=False)
    status = Column(status_solicitacao_enum, nullable=False)
    alterado_por = Column(Integer, ForeignKey("transp.usuarios_transp.id"), nullable=False)
    alterado_em = Column(TIMESTAMP, nullable=False, server_default=text("now()"))

    solicitacao = relationship("Solicitacao", back_populates="status_logs")


# Índices adicionais
Index("idx_motoristas_cnh", Motorista.cnh_numero)
Index("idx_veiculos_placa", Veiculo.placa)


