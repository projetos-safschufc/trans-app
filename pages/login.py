"""
Página de login do sistema.
"""
import streamlit as st
import time
from auth import authenticate_user, login_user, create_admin_user, reset_password_request, register_user
# Módulo ui_components removido - usando código simples


#st.set_page_config(page_title="Login", page_icon="🔐")

def redirect_to_dashboard():
    """Redireciona para o dashboard apropriado após login."""
    st.markdown("""
    <script>
    // Redirecionamento automático após login
    setTimeout(function() {
        window.location.reload();
    }, 500);
    </script>
    """, unsafe_allow_html=True)


def show_login_page():
    """Exibe a página de login."""
    # Cabeçalho simples
    st.title("🔐 Sistema de Transporte Hospitalar")
    st.markdown("**EBSERH - Empresa Brasileira de Serviços Hospitalares**")
    
    # Cria usuário admin se não existir
    create_admin_user()
    
    # Container principal expansivo
    st.markdown("""
    <div style="
        max-width: 100%;
        padding: 20px;
    ">
    """, unsafe_allow_html=True)
    
    # Abas para Login e Cadastro
    tab1, tab2 = st.tabs(["🔐 Login", "📝 Cadastro"])
    
    with tab1:
        # Opções de login removidas - formulário direto
        
        # Formulário de login centralizado
        with st.form("login_form"):
            st.markdown("""
            <div style="text-align: center; margin-bottom: 20px;">
                <h3 style="color: #1F2937; margin-bottom: 20px;">Acesso ao Sistema</h3>
            </div>
            """, unsafe_allow_html=True)
            
            email = st.text_input(
                "📧 Email", 
                placeholder="seu.email@hospital.com",
                help="Digite seu email cadastrado no sistema"
            )
            password = st.text_input(
                "🔒 Senha", 
                type="password", 
                placeholder="Digite sua senha",
                help="Digite sua senha de acesso"
            )
            
            col1, col2 = st.columns([1, 1])
            with col1:
                login_button = st.form_submit_button("🚀 Entrar", type="primary", use_container_width=True)
            with col2:
                forgot_password = st.form_submit_button("🔑 Esqueci minha senha", use_container_width=True)
            
            if login_button:
                if not email or not password:
                    st.error("❌ Por favor, preencha todos os campos.")
                else:
                    user_data = authenticate_user(email, password)
                    if user_data:
                        login_user(user_data)
                        
                        # Mostra mensagem de sucesso
                        st.success(f"✅ Bem-vindo, {user_data['nome']}!")
                        st.balloons()
                        
                        # Redirecionamento automático
                        redirect_to_dashboard()
                        
                        # Força o redirecionamento
                        st.rerun()
                    else:
                        st.error("❌ Email ou senha incorretos.")
            
            if forgot_password:
                if not email:
                    st.error("❌ Digite seu email para recuperar a senha.")
                else:
                    if reset_password_request(email):
                        st.success("✅ Instruções de recuperação foram enviadas para seu email.")
                    else:
                        st.error("❌ Email não encontrado no sistema.")
    
    with tab2:
        # Formulário de cadastro
        with st.form("register_form"):
            st.markdown("""
            <div style="text-align: center; margin-bottom: 20px;">
                <h3 style="color: #1F2937; margin-bottom: 20px;">Cadastro de Usuário</h3>
                <p style="color: #6B7280; margin-bottom: 20px;">Preencha os dados abaixo para criar sua conta</p>
            </div>
            """, unsafe_allow_html=True)
            
            nome = st.text_input(
                "👤 Nome Completo", 
                placeholder="Digite seu nome completo",
                help="Nome completo do usuário"
            )
            
            email = st.text_input(
                "📧 Email", 
                placeholder="seu.email@hospital.com",
                help="Email que será usado para login"
            )
            
            telefone = st.text_input(
                "📞 Telefone", 
                placeholder="(XX) XXXXX-XXXX",
                help="Telefone para contato (opcional)"
            )
            
            col1, col2 = st.columns([1, 1])
            with col1:
                senha = st.text_input(
                    "🔒 Senha", 
                    type="password", 
                    placeholder="Mínimo 6 caracteres",
                    help="Senha de acesso ao sistema"
                )
            with col2:
                confirmar_senha = st.text_input(
                    "🔒 Confirmar Senha", 
                    type="password", 
                    placeholder="Digite a senha novamente",
                    help="Confirme sua senha"
                )
            
            register_button = st.form_submit_button("📝 Criar Conta", type="primary", use_container_width=True)
            
            if register_button:
                if not nome or not email or not senha or not confirmar_senha:
                    st.error("❌ Por favor, preencha todos os campos obrigatórios.")
                else:
                    result = register_user(nome, email, senha, confirmar_senha, telefone)
                    if result["success"]:
                        st.success(f"✅ {result['message']}")
                        st.info("🎉 Agora você pode fazer login com suas credenciais!")
                    else:
                        st.error(f"❌ {result['message']}")
    
    # Fechar container principal
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Informações de teste
    #with st.expander("ℹ️ Informações para teste", expanded=False):
    #    st.info("""
    #    **👨‍💼 Usuário Administrador:**
    #    - **Email:** admin@transporte.com
    #    - **Senha:** admin123

    #    **📝 Para criar novos usuários, use o painel administrativo após fazer login.**
    #    """)
    
    # Rodapé simples
    #st.markdown("---")
    st.markdown("© 2025 EBSERH - Sistema de Transporte Hospitalar")


if __name__ == "__main__":
    show_login_page()
