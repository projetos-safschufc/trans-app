"""
Módulo de autenticação para o sistema de transporte hospitalar.
"""
import streamlit as st
import hashlib
import secrets
from datetime import datetime
from sqlalchemy.orm import Session
from sqlalchemy import and_
from db import SessionLocal
from app.models import UsuarioTransp


def hash_password(password: str) -> str:
    """
    Gera hash da senha usando SHA-256 com salt.
    
    Args:
        password: Senha em texto plano
        
    Returns:
        str: Hash da senha com salt
    """
    salt = secrets.token_hex(16)
    password_hash = hashlib.sha256((password + salt).encode()).hexdigest()
    return f"{salt}:{password_hash}"


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verifica se a senha em texto plano corresponde ao hash.
    
    Args:
        plain_password: Senha em texto plano
        hashed_password: Hash da senha com salt
        
    Returns:
        bool: True se a senha está correta
    """
    try:
        salt, stored_hash = hashed_password.split(":", 1)
        password_hash = hashlib.sha256((plain_password + salt).encode()).hexdigest()
        return password_hash == stored_hash
    except ValueError:
        return False


def authenticate_user(email: str, password: str) -> dict:
    """
    Autentica um usuário com email e senha.
    
    Args:
        email: Email do usuário
        password: Senha em texto plano
        
    Returns:
        dict: Dados do usuário autenticado ou None se falhou
    """
    db = SessionLocal()
    try:
        user = db.query(UsuarioTransp).filter(
            and_(
                UsuarioTransp.email == email,
                UsuarioTransp.status == "ativo"
            )
        ).first()
        
        if user and verify_password(password, user.senha_hash):
            # Atualiza último login
            user.ultimo_login = datetime.now()
            db.commit()
            
            # Retorna dados do usuário como dicionário para evitar DetachedInstanceError
            return {
                'id': user.id,
                'nome': user.nome,
                'email': user.email,
                'perfil': user.perfil,
                'status': user.status,
                'ultimo_login': user.ultimo_login
            }
        return None
    finally:
        db.close()


def create_user(nome: str, email: str, password: str, perfil: str = "user", telefone: str = None) -> UsuarioTransp:
    """
    Cria um novo usuário no sistema.
    
    Args:
        nome: Nome do usuário
        email: Email do usuário
        password: Senha em texto plano
        perfil: Perfil do usuário (admin/user)
        telefone: Telefone do usuário (opcional)
        
    Returns:
        UsuarioTransp: Usuário criado
    """
    db = SessionLocal()
    try:
        # Verifica se email já existe
        existing_user = db.query(UsuarioTransp).filter(UsuarioTransp.email == email).first()
        if existing_user:
            raise ValueError("Email já cadastrado")
        
        # Cria novo usuário
        hashed_password = hash_password(password)
        user = UsuarioTransp(
            nome=nome,
            email=email,
            senha_hash=hashed_password,
            fone=telefone.strip() if telefone else None,
            perfil=perfil,
            status="ativo"
        )
        
        db.add(user)
        db.commit()
        db.refresh(user)
        return user
    finally:
        db.close()


def get_current_user() -> UsuarioTransp:
    """
    Obtém o usuário atual da sessão.
    
    Returns:
        UsuarioTransp: Usuário atual ou None se não logado
    """
    if "user_id" not in st.session_state:
        return None
    
    db = SessionLocal()
    try:
        user = db.query(UsuarioTransp).filter(
            UsuarioTransp.id == st.session_state.user_id
        ).first()
        return user
    finally:
        db.close()


def login_user(user_data: dict):
    """
    Faz login do usuário na sessão.
    
    Args:
        user_data: Dados do usuário (dicionário)
    """
    # session_manager removido - usando st.session_state diretamente
    st.session_state['user_id'] = user_data['id']
    st.session_state['user_nome'] = user_data['nome']
    st.session_state['user_email'] = user_data['email']
    st.session_state['user_perfil'] = user_data['perfil']


def logout_user():
    """
    Faz logout do usuário da sessão.
    """
    # session_manager removido - usando st.session_state diretamente
    for key in ['user_id', 'user_nome', 'user_email', 'user_perfil']:
        if key in st.session_state:
            del st.session_state[key]


def is_logged_in() -> bool:
    """
    Verifica se o usuário está logado.
    
    Returns:
        bool: True se logado
    """
    # session_manager removido - usando st.session_state diretamente
    return st.session_state.get('user_id') is not None


def get_current_user() -> dict:
    """
    Obtém dados do usuário atual da sessão.
    
    Returns:
        dict: Dados do usuário atual ou None se não logado
    """
    # session_manager removido - usando st.session_state diretamente
    if st.session_state.get('user_id'):
        return {
            'id': st.session_state.get('user_id'),
            'nome': st.session_state.get('user_nome'),
            'email': st.session_state.get('user_email'),
            'perfil': st.session_state.get('user_perfil')
        }
    return None


def is_admin() -> bool:
    """
    Verifica se o usuário atual é administrador.
    
    Returns:
        bool: True se é admin
    """
    # session_manager removido - usando st.session_state diretamente
    return st.session_state.get('user_perfil') == 'admin'


def require_login():
    """
    Decorator para exigir login. Redireciona para login se não logado.
    """
    if not is_logged_in():
        st.warning("Você precisa fazer login para acessar esta página.")
        st.stop()


def require_admin():
    """
    Decorator para exigir perfil de administrador.
    """
    require_login()
    if not is_admin():
        st.error("Acesso negado. Apenas administradores podem acessar esta página.")
        st.stop()


def change_password(user_id: int, old_password: str, new_password: str) -> bool:
    """
    Altera a senha do usuário.
    
    Args:
        user_id: ID do usuário
        old_password: Senha atual
        new_password: Nova senha
        
    Returns:
        bool: True se alteração foi bem-sucedida
    """
    db = SessionLocal()
    try:
        user = db.query(UsuarioTransp).filter(UsuarioTransp.id == user_id).first()
        if not user or not verify_password(old_password, user.senha_hash):
            return False
        
        user.senha_hash = hash_password(new_password)
        user.data_atualizacao = datetime.now()
        db.commit()
        return True
    finally:
        db.close()


def reset_password_request(email: str) -> bool:
    """
    Simula solicitação de reset de senha (sem envio real de email).
    
    Args:
        email: Email do usuário
        
    Returns:
        bool: True se email existe
    """
    db = SessionLocal()
    try:
        user = db.query(UsuarioTransp).filter(UsuarioTransp.email == email).first()
        if user:
            # Em um sistema real, aqui seria enviado um email
            st.info(f"Email de recuperação seria enviado para: {email}")
            return True
        return False
    finally:
        db.close()


def create_admin_user():
    """
    Cria usuário administrador padrão se não existir.
    """
    db = SessionLocal()
    try:
        admin = db.query(UsuarioTransp).filter(
            UsuarioTransp.email == "admin@transporte.com"
        ).first()
        
        if not admin:
            admin = UsuarioTransp(
                nome="Administrador",
                email="admin@transporte.com",
                senha_hash=hash_password("admin123"),
                perfil="admin",
                status="ativo"
            )
            db.add(admin)
            db.commit()
            st.success("Usuário administrador criado: admin@transporte.com / admin123")
    finally:
        db.close()


def register_user(nome: str, email: str, senha: str, confirmar_senha: str, telefone: str = None, perfil: str = "user") -> dict:
    """
    Registra um novo usuário no sistema.
    
    Args:
        nome: Nome completo do usuário
        email: Email do usuário
        senha: Senha do usuário
        confirmar_senha: Confirmação da senha
        telefone: Telefone do usuário (opcional)
        perfil: Perfil do usuário (padrão: "usuario")
        
    Returns:
        dict: Resultado do cadastro com status e mensagem
    """
    # Validações básicas
    if not nome or not email or not senha or not confirmar_senha:
        return {
            "success": False,
            "message": "Todos os campos são obrigatórios."
        }
    
    if len(senha) < 6:
        return {
            "success": False,
            "message": "A senha deve ter pelo menos 6 caracteres."
        }
    
    if senha != confirmar_senha:
        return {
            "success": False,
            "message": "As senhas não coincidem."
        }
    
    # Validação básica de email
    if "@" not in email or "." not in email:
        return {
            "success": False,
            "message": "Email inválido."
        }
    
    db = SessionLocal()
    try:
        # Verifica se o email já existe
        existing_user = db.query(UsuarioTransp).filter(
            UsuarioTransp.email == email
        ).first()
        
        if existing_user:
            return {
                "success": False,
                "message": "Este email já está cadastrado no sistema."
            }
        
        # Cria o novo usuário
        new_user = UsuarioTransp(
            nome=nome.strip(),
            email=email.lower().strip(),
            senha_hash=hash_password(senha),
            fone=telefone.strip() if telefone else None,
            perfil=perfil,
            status="ativo",
            ultimo_login=None
        )
        
        db.add(new_user)
        db.commit()
        
        return {
            "success": True,
            "message": f"Usuário {nome} cadastrado com sucesso!",
            "user": {
                "id": new_user.id,
                "nome": new_user.nome,
                "email": new_user.email,
                "perfil": new_user.perfil
            }
        }
        
    except Exception as e:
        db.rollback()
        return {
            "success": False,
            "message": f"Erro ao cadastrar usuário: {str(e)}"
        }
    finally:
        db.close()
