import streamlit as st
from sqlalchemy import text

from db import engine, create_tables, optimize_postgresql_connection, SessionLocal
from app.models import (
    Setor,
    Local,
    UsuarioTransp,
    Veiculo,
    Motorista,
    Solicitacao,
)
from auth import is_logged_in, is_admin, get_current_user, logout_user
from pages.login import show_login_page
from pages.dashboard_user import show_user_dashboard
from pages.dashboard_admin import show_admin_dashboard
# ui_components removido - usando apenas custom_css


st.set_page_config(page_title="Transporte Hospitalar", page_icon="🚑", layout="wide")


def init_db():
    optimize_postgresql_connection()
    create_tables()


def main():
    # Aplica estilização personalizada (removida - usando apenas custom_css)
    # init_db() - comentado para evitar problemas de inicialização
    
    # Verifica se usuário está logado
    if not is_logged_in():
        show_login_page()
        return
    
    # Redireciona baseado no perfil
    if is_admin():
        show_admin_dashboard()
    else:
        show_user_dashboard()


if __name__ == "__main__":
    main()


