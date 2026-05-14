"""
Dashboard do administrador.
"""
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime, date, timedelta
import time
from sqlalchemy.orm import Session
from sqlalchemy import func, and_
from db import SessionLocal
from app.models import (
    Solicitacao, Local, Setor, UsuarioTransp, 
    Veiculo, Motorista, StatusLog, HistoricoTransp
)
from auth import get_current_user, logout_user, create_user, is_admin
# Módulos removidos - funcionalidades básicas apenas


def show_admin_dashboard():
    """Exibe o dashboard do administrador."""
    if not is_admin():
        st.error("❌ Acesso negado. Apenas administradores podem acessar esta página.")
        return
    
    user = get_current_user()
    if not user:
        st.error("❌ Usuário não encontrado.")
        return
    
    # Cabeçalho padronizado
    st.title(f"👨‍💼 Painel Administrativo - {user['nome']}")
    st.markdown("Administração do Sistema de Transporte Hospitalar")
    
    # Sidebar
    with st.sidebar:
        st.markdown("### 🔧 Administração")
        st.markdown(f"**Usuário:** {user['nome']}")
        st.markdown(f"**Perfil:** {user['perfil'].title()}")
        st.markdown("**Acesso:** Administrador")
        
        st.divider()
        
        if st.button("🚪 Sair"):
            logout_user()
            st.rerun()
    
    # Tabs principais
    tab1, tab2, tab3, tab4, tab5, tab6, tab7, tab8 = st.tabs([
        "📊 Dashboard", "📋 Solicitações", "👥 Usuários", "🚗 Veículos", "👨‍💼 Motoristas", 
        "🏥 Locais", "🏢 Setores", "📚 Histórico"
    ])
    
    with tab1:
        show_admin_overview()
    
    with tab2:
        show_requests_management()
    
    with tab3:
        show_users_management()
    
    with tab4:
        show_vehicles_management()
    
    with tab5:
        show_drivers_management()
    
    with tab6:
        show_locations_management()
    
    with tab7:
        show_sectors_management()
    
    with tab8:
        show_historico_management()
    
    # Funcionalidades removidas - apenas funcionalidades básicas disponíveis


def show_admin_overview():
    """Exibe visão geral administrativa."""
    db = SessionLocal()
    try:
        # Estatísticas gerais
        total_solicitacoes = db.query(Solicitacao).count()
        solicitacoes_pendentes = db.query(Solicitacao).filter(Solicitacao.status == "aguardando").count()
        solicitacoes_em_andamento = db.query(Solicitacao).filter(Solicitacao.status == "em andamento").count()
        solicitacoes_concluidas = db.query(Solicitacao).filter(Solicitacao.status == "concluído").count()
        solicitacoes_recusadas = db.query(Solicitacao).filter(Solicitacao.status == "recusado").count()
        
        total_usuarios = db.query(UsuarioTransp).count()
        usuarios_ativos = db.query(UsuarioTransp).filter(UsuarioTransp.status == "ativo").count()
        total_veiculos = db.query(Veiculo).filter(Veiculo.ativo == True).count()
        total_motoristas = db.query(Motorista).filter(Motorista.ativo == True).count()
        
        # Alertas administrativos
        st.markdown("### 🚨 Alertas Administrativos")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if solicitacoes_pendentes > 5:
                st.error(f"⚠️ {solicitacoes_pendentes} solicitações pendentes - requer atenção!")
            elif solicitacoes_pendentes > 0:
                st.warning(f"📋 {solicitacoes_pendentes} solicitação(ões) aguardando aprovação")
            else:
                st.success("✅ Nenhuma solicitação pendente")
        
        with col2:
            solicitacoes_urgentes = db.query(Solicitacao).filter(
                Solicitacao.prioridade == "URGENTE",
                Solicitacao.status == "aguardando"
            ).count()
            if solicitacoes_urgentes > 0:
                st.error(f"🚨 {solicitacoes_urgentes} solicitação(ões) urgente(s) pendente(s)!")
            else:
                st.success("✅ Nenhuma solicitação urgente pendente")
        
        with col3:
            solicitacoes_hoje = db.query(Solicitacao).filter(
                Solicitacao.data_embarque == date.today()
            ).count()
            if solicitacoes_hoje > 0:
                st.info(f"📅 {solicitacoes_hoje} solicitação(ões) agendada(s) para hoje")
            else:
                st.info("📅 Nenhuma solicitação para hoje")
        
        st.divider()
        
        # Recursos do sistema - Formato moderno com cartões
        st.markdown("### 🏢 Recursos do Sistema")
        
        # Calcular eficiência
        if total_solicitacoes > 0:
            eficiencia = (solicitacoes_concluidas / total_solicitacoes) * 100
        else:
            eficiencia = 0
        
        # Layout de cartões modernos
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                padding: 20px;
                border-radius: 15px;
                color: white;
                text-align: center;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                margin-bottom: 10px;
            ">
                <h3 style="margin: 0; font-size: 24px; font-weight: bold;">👥</h3>
                <h2 style="margin: 10px 0 5px 0; font-size: 28px; font-weight: bold;">{}/{}</h2>
                <p style="margin: 0; font-size: 14px; opacity: 0.9;">Usuários</p>
            </div>
            """.format(usuarios_ativos, total_usuarios), unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                padding: 20px;
                border-radius: 15px;
                color: white;
                text-align: center;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                margin-bottom: 10px;
            ">
                <h3 style="margin: 0; font-size: 24px; font-weight: bold;">🚗</h3>
                <h2 style="margin: 10px 0 5px 0; font-size: 28px; font-weight: bold;">{}</h2>
                <p style="margin: 0; font-size: 14px; opacity: 0.9;">Veículos</p>
            </div>
            """.format(total_veiculos), unsafe_allow_html=True)
        
        with col3:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
                padding: 20px;
                border-radius: 15px;
                color: white;
                text-align: center;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                margin-bottom: 10px;
            ">
                <h3 style="margin: 0; font-size: 24px; font-weight: bold;">👨‍💼</h3>
                <h2 style="margin: 10px 0 5px 0; font-size: 28px; font-weight: bold;">{}</h2>
                <p style="margin: 0; font-size: 14px; opacity: 0.9;">Motoristas</p>
            </div>
            """.format(total_motoristas), unsafe_allow_html=True)
        
        with col4:
            st.markdown("""
            <div style="
                background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
                padding: 20px;
                border-radius: 15px;
                color: white;
                text-align: center;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
                margin-bottom: 10px;
            ">
                <h3 style="margin: 0; font-size: 24px; font-weight: bold;">📈</h3>
                <h2 style="margin: 10px 0 5px 0; font-size: 28px; font-weight: bold;">{:.1f}%</h2>
                <p style="margin: 0; font-size: 14px; opacity: 0.9;">Eficiência</p>
            </div>
            """.format(eficiencia), unsafe_allow_html=True)
        
        # Gráficos de distribuição em barras horizontais
        if total_solicitacoes > 0:
            st.markdown("### 📈 Distribuição de Solicitações")
            col1, col2 = st.columns(2)
            
            with col1:
                # Gráfico de status - Barras horizontais
                status_data = {
                    "Concluídas": solicitacoes_concluidas,
                    "Em Andamento": solicitacoes_em_andamento,
                    "Pendentes": solicitacoes_pendentes,
                    "Recusadas": solicitacoes_recusadas
                }
                
                # Criar gráfico horizontal com Plotly
                fig_status = go.Figure(data=[
                    go.Bar(
                        y=list(status_data.keys()),
                        x=list(status_data.values()),
                        orientation='h',
                        marker_color=['#28a745', '#007bff', '#ffc107', '#dc3545'],
                        text=list(status_data.values()),
                        textposition='auto',
                    )
                ])
                
                fig_status.update_layout(
                    title="Distribuição de Solicitações",
                    xaxis_title="Quantidade",
                    yaxis_title="Status",
                    height=300,
                    showlegend=False,
                    margin=dict(l=0, r=0, t=30, b=0)
                )
                
                st.plotly_chart(fig_status, use_container_width=True)
            
            with col2:
                # Gráfico de prioridades - Barras horizontais
                prioridades = db.query(Solicitacao.prioridade, func.count(Solicitacao.id_solicitacao)).group_by(Solicitacao.prioridade).all()
                if prioridades:
                    prioridade_data = {p[0]: p[1] for p in prioridades}
                    
                    # Criar gráfico horizontal com Plotly
                    fig_prioridade = go.Figure(data=[
                        go.Bar(
                            y=list(prioridade_data.keys()),
                            x=list(prioridade_data.values()),
                            orientation='h',
                            marker_color=['#dc3545', '#fd7e14', '#ffc107', '#28a745'],
                            text=list(prioridade_data.values()),
                            textposition='auto',
                        )
                    ])
                    
                    fig_prioridade.update_layout(
                        title="Distribuição por Prioridade",
                        xaxis_title="Quantidade",
                        yaxis_title="Prioridade",
                        height=300,
                        showlegend=False,
                        margin=dict(l=0, r=0, t=30, b=0)
                    )
                    
                    st.plotly_chart(fig_prioridade, use_container_width=True)
                else:
                    st.info("Nenhuma prioridade encontrada")
        
        # Solicitações recentes
        st.markdown("### 📋 Solicitações Recentes")
        
        # Filtros para solicitações recentes
        st.markdown("#### 🔍 Filtros")
        filter_col1, filter_col2, filter_col3, filter_col4 = st.columns(4)
        
        with filter_col1:
            # Filtro por Setor
            setores = db.query(Setor.setor_controle).distinct().all()
            setor_options = ["Todos"] + [s[0] for s in setores if s[0]]
            setor_filter = st.selectbox("Setor", setor_options, key="setor_filter_recent")
        
        with filter_col2:
            # Filtro por Prioridade
            prioridade_filter = st.selectbox(
                "Prioridade", 
                ["Todas", "BAIXA", "MÉDIA", "ALTA", "URGENTE"], 
                key="prioridade_filter_recent"
            )
        
        with filter_col3:
            # Filtro por Motorista
            motoristas = db.query(Motorista.nome).filter(Motorista.ativo == True).distinct().all()
            motorista_options = ["Todos"] + [m[0] for m in motoristas if m[0]]
            motorista_filter = st.selectbox("Motorista", motorista_options, key="motorista_filter_recent")
        
        with filter_col4:
            # Filtro por Status
            status_filter = st.selectbox(
                "Status", 
                ["Todos", "aguardando", "em andamento", "concluído", "recusado"], 
                key="status_filter_recent"
            )
        
        # Aplicar filtros na query
        query = db.query(Solicitacao)
        
        if setor_filter != "Todos":
            query = query.join(Setor).filter(Setor.setor_controle == setor_filter)
        
        if prioridade_filter != "Todas":
            query = query.filter(Solicitacao.prioridade == prioridade_filter)
        
        if motorista_filter != "Todos":
            query = query.join(Motorista).filter(Motorista.nome == motorista_filter)
        
        if status_filter != "Todos":
            query = query.filter(Solicitacao.status == status_filter)
        
        recent_requests = query.order_by(Solicitacao.criado_em.desc()).limit(10).all()
        
        # Mostrar contador de resultados e botão para limpar filtros
        col_count, col_clear = st.columns([3, 1])
        with col_count:
            total_filtered = query.count()
            st.caption(f"📊 Mostrando {len(recent_requests)} de {total_filtered} solicitações")
        with col_clear:
            if st.button("🔄 Limpar Filtros", key="clear_filters_recent", type="secondary"):
                # Limpar os filtros resetando os selectboxes
                for key in ["setor_filter_recent", "prioridade_filter_recent", "motorista_filter_recent", "status_filter_recent"]:
                    if key in st.session_state:
                        del st.session_state[key]
                st.rerun()
        
        if recent_requests:
            for req in recent_requests:
                with st.container():
                    col1, col2, col3, col4, col5, col6, col7, col8, col9 = st.columns([2, 1, 0.6, 0.8, 1, 1, 1, 0.8, 1])
                    
                    with col1:
                        st.write("<h3 style='margin: 0; font-size: 14px; font-weight: bold; color: green;'>Data/Horário</h3>", unsafe_allow_html=True)                                            
                        st.write(f"📅 {req.data_embarque.strftime('%d/%m/%Y')} às {req.hora_embarque.strftime('%H:%M')}")
                    with col2:
                        st.write("<h3 style='margin: 0; font-size: 14px; font-weight: bold; color: green;'>Setor</h3>", unsafe_allow_html=True)
                        st.write(f'{req.setor.setor_controle}')                     
                        
                    
                    with col3:
                        st.write("<h3 style='margin: 0; font-size: 14px; font-weight: bold; color: green;'>Prioridade</h3>", unsafe_allow_html=True)
                        if req.prioridade:
                            priority_colors = {
                                "BAIXA": "🟢",
                                "MÉDIA": "🟡", 
                                "ALTA": "🟠",
                                "URGENTE": "🔴"
                            }
                            icon = priority_colors.get(req.prioridade, "⚪")
                            st.write(f"{icon} {req.prioridade}")
                    
                    with col4:
                        st.write("<h3 style='margin: 0; font-size: 14px; font-weight: bold; color: green;'>Status</h3>", unsafe_allow_html=True)
                        status_config = {
                            "aguardando": ("🟡", "Aguardando"),
                            "em andamento": ("🔵", "Em Andamento"), 
                            "concluído": ("🟢", "Concluído"),
                            "recusado": ("🔴", "Recusado")
                        }
                        icon, text = status_config.get(req.status, ("⚪", req.status.title()))
                        st.write(f"{icon} {text}")
                    with col5:
                        st.write("<h3 style='margin: 0; font-size: 14px; font-weight: bold; color: green;'>Veículo</h3>", unsafe_allow_html=True)
                        if req.veiculo:
                            st.write(f"🚗 {req.veiculo.nome}")
                        else:
                            st.write("🚗 Não alocado")
                    
                    with col6: # motorista
                        st.write("<h3 style='margin: 0; font-size: 14px; font-weight: bold; color: green;'>Morotista</h3>", unsafe_allow_html=True)
                        st.write(f"👤 {req.motorista.nome if req.motorista else 'N/A'}")

                    with col7:
                        st.write("<h3 style='margin: 0; font-size: 14px; font-weight: bold; color: green;'>Passageiro</h3>", unsafe_allow_html=True)
                        #st.write(f"Data/Hora: 📅 {req.data_embarque} às {req.hora_embarque}")
                        st.write(f"**#{req.id_solicitacao} - {req.passageiro}**")                        

                    with col8:
                        st.write("<h3 style='margin: 0; font-size: 14px; font-weight: bold; color: green;'>Serviço</h3>", unsafe_allow_html=True)
                        st.write(f"🚗 {req.tipo_transporte}")
                    
                    with col9:
                        st.write("<h3 style='margin: 0; font-size: 14px; font-weight: bold; color: green;'>Destino</h3>", unsafe_allow_html=True)
                        # Usar nome_local_destino_livre se disponível, senão local_destino.nome, senão N/A
                        destino = req.nome_local_destino_livre if req.nome_local_destino_livre else (req.local_destino.nome if req.local_destino else 'N/A')
                        st.write(f"📝 {destino}")
                    
                    st.divider()
        else:
            st.info("Nenhuma solicitação encontrada.")
            
    finally:
        db.close()


def show_requests_management():
    """Gerencia solicitações."""
    st.subheader("Gestão de Solicitações")
    
    user = get_current_user()
    db = SessionLocal()
    try:
        # Filtros (igual à imagem)
        st.write("### 🔍 Filtros")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            status_filter = st.selectbox(
                "**Filtrar por Status**",
                ["Todos", "aguardando", "em andamento", "concluído", "recusado"],
                help="Selecione o status das solicitações"
            )
        
        with col2:
            prioridade_filter = st.selectbox(
                "**Filtrar por Prioridade**",
                ["Todas", "BAIXA", "MÉDIA", "ALTA", "URGENTE"],
                help="Selecione a prioridade das solicitações"
            )
        
        with col3:
            data_filter = st.date_input(
                "**Filtrar por Data**", 
                value=None,
                help="Selecione uma data específica (formato: YYYY/MM/DD)"
            )
        
        # Botão para limpar filtros
        if st.button("🔄 Limpar Filtros", help="Remove todos os filtros aplicados"):
            st.rerun()
        
        st.divider()
        
        # Query com filtros
        query = db.query(Solicitacao)
        
        if status_filter != "Todos":
            query = query.filter(Solicitacao.status == status_filter)
        
        if prioridade_filter != "Todas":
            query = query.filter(Solicitacao.prioridade == prioridade_filter)
        
        if data_filter:
            query = query.filter(Solicitacao.data_embarque == data_filter)
        
        solicitacoes = query.order_by(Solicitacao.criado_em.desc()).all()
        
        # Contador de resultados
        st.write(f"**📊 Resultados encontrados: {len(solicitacoes)} solicitação(ões)**")
        
        if solicitacoes:
            for sol in solicitacoes:
                # Status com cor baseado no estado
                status_colors = {
                    "aguardando": "🟡",
                    "em andamento": "🔵", 
                    "concluído": "🟢",
                    "recusado": "🔴"
                }
                status_icon = status_colors.get(sol.status, "⚪")
                
                with st.expander(f"{status_icon} Solicitação #{sol.id_solicitacao} - {sol.passageiro} ({sol.status.title()})"):
                    # Layout de 4 colunas igual à imagem
                    col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
                    
                    # Coluna 1: Data/Hora, Tipo, Retorno, Prioridade, Descrição
                    with col1:
                        st.write(f"**Data/Hora:** {sol.data_embarque.strftime('%d/%m/%Y')} às {sol.hora_embarque.strftime('%H:%M')}")
                        st.write(f"**Tipo:** {sol.tipo_transporte}")
                        if sol.hora_retorno:
                            st.write(f"**Retorno:** {sol.hora_retorno}")
                        st.write(f"**Prioridade:** {sol.prioridade}")
                        if sol.descricao:
                            st.write(f"**Descrição:** {sol.descricao}")
                    
                    # Coluna 2: Setor, Veículo, Destino
                    with col2:
                        st.write(f"**Setor:** {sol.setor.setor_controle}")
                        st.write(f"**Veículo:** {sol.veiculo.nome if sol.veiculo else 'N/A'}")
                        destino = sol.nome_local_destino_livre if sol.nome_local_destino_livre else (sol.local_destino.nome if sol.local_destino else 'N/A')
                        st.write(f"**Destino:** {destino}")
                        st.write(f"**Usuário:** {sol.usuario.nome}")
                    
                    # Coluna 3: Partida, Placa, Status
                    with col3:
                        st.write(f"**Partida:** {sol.local_partida.nome if sol.local_partida else 'N/A'}")
                        st.write(f"**Placa:** {sol.veiculo.placa if sol.veiculo else 'N/A'}")
                        st.write(f"**Status:** {sol.status.title()}")
                        st.write(f"**Fone Usuário:** {sol.usuario.fone if sol.usuario.fone else 'N/A'}")
                    
                    # Coluna 4: Passageiro, Motorista, Ações
                    with col4:
                        st.write(f"**Passageiro:** {sol.passageiro}")
                        st.write(f"**Motorista:** {sol.motorista.nome if sol.motorista else 'N/A'}")
                        st.write("**Ações:**")
                        
                        # Botão Gerar PDF
                        if st.button(f"📄 Gerar PDF", 
                                   key=f"pdf_{sol.id_solicitacao}",
                                   help="Gerar PDF da solicitação"):
                            # Importar função de geração de PDF
                            from pdf_generator import generate_solicitacao_pdf
                            
                            try:
                                with st.spinner("Gerando PDF..."):
                                    pdf_bytes = generate_solicitacao_pdf(sol)
                                
                                # Nome do arquivo seguro
                                safe_name = "".join(c for c in sol.passageiro if c.isalnum() or c in (' ', '-', '_')).rstrip()
                                file_name = f"solicitacao_{sol.id_solicitacao}_{safe_name.replace(' ', '_')}.pdf"
                                
                                st.download_button(
                                    label="💾 Download PDF",
                                    data=pdf_bytes,
                                    file_name=file_name,
                                    mime="application/pdf",
                                    key=f"download_{sol.id_solicitacao}"
                                )
                                st.success("PDF gerado com sucesso!")
                            except Exception as e:
                                st.error(f"Erro ao gerar PDF: {str(e)}")
                                st.error("Verifique se a biblioteca 'reportlab' está instalada: pip install reportlab")


                    # Seção de edição de veículo, placa e motorista
                    if sol.status == "aguardando":
                        st.divider()
                        st.markdown("### 🚗 Editar Alocação de Recursos")
                        
                        # Botão para ativar edição
                        if st.button(f"✏️ Editar Veículo/Motorista", 
                                   key=f"edit_allocation_{sol.id_solicitacao}",
                                   help="Editar prioridade, veículo, placa e motorista da solicitação"):
                            st.session_state[f"editing_allocation_{sol.id_solicitacao}"] = True
                            st.rerun()
                        
                        # Formulário de edição inline
                        if st.session_state.get(f"editing_allocation_{sol.id_solicitacao}", False):
                            with st.form(f"edit_allocation_form_{sol.id_solicitacao}"):
                                col_edit0, col_edit1, col_edit2, col_edit3 = st.columns(4)
                                
                                with col_edit0:
                                    #st.write("<h3 style='margin: 0; font-size: 14px; font-weight: bold; color: green;'>Prioridade</h3>", unsafe_allow_html=True)
                                    prioridade_options = ["BAIXA", "MÉDIA", "ALTA", "URGENTE"]
                                    prioridade_index = prioridade_options.index(sol.prioridade) if sol.prioridade in prioridade_options else 1
                                    nova_prioridade = st.selectbox(
                                        "Prioridade",
                                        prioridade_options,
                                        index=prioridade_index,
                                        key=f"prioridade_edit_{sol.id_solicitacao}",
                                        help="Alterar prioridade da solicitação"
                                    )
                                    
                                with col_edit1:
                                    # Buscar veículos ativos
                                    veiculos = db.query(Veiculo).filter(Veiculo.ativo == True).all()
                                    veiculo_options = [(None, "Selecione um veículo...")] + [(v.id_veiculo, f"{v.nome} - {v.placa}") for v in veiculos]
                                    selected_veiculo = st.selectbox(
                                        "Veículo",
                                        options=veiculo_options,
                                        format_func=lambda x: x[1] if x else "Selecione um veículo...",
                                        index=0 if not sol.veiculo else next((i for i, (id_v, _) in enumerate(veiculo_options) if id_v == sol.veiculo.id_veiculo), 0),
                                        key=f"veiculo_edit_{sol.id_solicitacao}",
                                        help="Selecione o veículo para esta solicitação"
                                    )
                                
                                with col_edit2:
                                    # Placa (será preenchida automaticamente baseada no veículo selecionado)
                                    if selected_veiculo and selected_veiculo[0]:
                                        selected_vehicle_obj = next((v for v in veiculos if v.id_veiculo == selected_veiculo[0]), None)
                                        placa_value = selected_vehicle_obj.placa if selected_vehicle_obj else ""
                                    else:
                                        placa_value = ""
                                    
                                    st.text_input(
                                        "Placa",
                                        value=placa_value,
                                        disabled=True,
                                        help="Placa será preenchida automaticamente baseada no veículo selecionado",
                                        key=f"placa_edit_{sol.id_solicitacao}"
                                    )
                                
                                with col_edit3:
                                    # Buscar motoristas ativos
                                    motoristas = db.query(Motorista).filter(Motorista.ativo == True).all()
                                    motorista_options = [(None, "Selecione um motorista...")] + [(m.id_motorista, f"{m.nome} - {m.cnh_categoria}") for m in motoristas]
                                    selected_motorista = st.selectbox(
                                        "Motorista",
                                        options=motorista_options,
                                        format_func=lambda x: x[1] if x else "Selecione um motorista...",
                                        index=0 if not sol.motorista else next((i for i, (id_m, _) in enumerate(motorista_options) if id_m == sol.motorista.id_motorista), 0),
                                        key=f"motorista_edit_{sol.id_solicitacao}",
                                        help="Selecione o motorista para esta solicitação"
                                    )
                                
                                # Botões de ação
                                col_save, col_cancel = st.columns(2)
                                
                                with col_save:
                                    if st.form_submit_button("💾 Salvar Alterações", type="primary", use_container_width=True):
                                        try:
                                            # Atualizar prioridade
                                            sol.prioridade = nova_prioridade
                                            
                                            # Atualizar veículo
                                            if selected_veiculo and selected_veiculo[0]:
                                                sol.id_veiculo = selected_veiculo[0]
                                            else:
                                                sol.id_veiculo = None
                                            
                                            # Atualizar motorista
                                            if selected_motorista and selected_motorista[0]:
                                                sol.id_motorista = selected_motorista[0]
                                            else:
                                                sol.id_motorista = None
                                            
                                            sol.atualizado_em = datetime.now()
                                            db.commit()
                                            
                                            st.success("✅ Alocação de recursos atualizada com sucesso!")
                                            st.session_state[f"editing_allocation_{sol.id_solicitacao}"] = False
                                            st.rerun()
                                            
                                        except Exception as e:
                                            st.error(f"❌ Erro ao atualizar alocação: {str(e)}")
                                            db.rollback()
                                
                                with col_cancel:
                                    if st.form_submit_button("❌ Cancelar", use_container_width=True):
                                        st.session_state[f"editing_allocation_{sol.id_solicitacao}"] = False
                                        st.rerun()
                        
                        st.divider()
                        
                        # Botões de ação e observações
                        col_actions, col_obs = st.columns([2, 3])
                        
                        with col_actions:
                            col_aprove, col_reject = st.columns(2)
                            
                            with col_aprove:
                                if st.button(f"✅ Aprovar #{sol.id_solicitacao}", 
                                           key=f"approve_{sol.id_solicitacao}",
                                           use_container_width=True):
                                    sol.status = "em andamento"
                                    sol.atualizado_em = datetime.now()
                                    db.commit()
                                    st.success("Solicitação aprovada!")
                                    st.rerun()
                            
                            with col_reject:
                                if st.button(f"❌ Recusar #{sol.id_solicitacao}", 
                                           key=f"reject_{sol.id_solicitacao}",
                                           use_container_width=True):
                                    sol.status = "recusado"
                                    sol.atualizado_em = datetime.now()
                                    db.commit()
                                    st.success("Solicitação recusada!")
                                    st.rerun()
                            
                            with col_obs:
                            #st.write("**Observações para #{}**".format(sol.id_solicitacao))
                                observacoes = st.text_area(
                                    f"Observações para #{sol.id_solicitacao}",
                                    key=f"obs_{sol.id_solicitacao}",
                                placeholder="Adicione observações sobre a decisão...",
                                height=50
                                )
                            if st.button(f"💬 Salvar Observações #{sol.id_solicitacao}", 
                                        key=f"save_obs_{sol.id_solicitacao}"):
                                    if observacoes:
                                        sol.observacoes_admin = observacoes
                                        db.commit()
                                        st.success("Observações salvas!")
                                        st.rerun()
                            else:
                                    st.warning("Digite uma observação antes de salvar.")
                        
                        # Alocação de veículo e motorista
                        if sol.status == "em andamento" and not sol.id_veiculo:
                            st.write("**Alocar Recursos:**")
                            
                            # Veículos disponíveis
                            veiculos = db.query(Veiculo).filter(Veiculo.ativo == True).all()
                            if veiculos:
                                veiculo_options = [(v.id_veiculo, f"{v.nome} - {v.placa}") for v in veiculos]
                                veiculo_selected = st.selectbox(
                                    "Selecionar Veículo",
                                    options=veiculo_options,
                                    format_func=lambda x: x[1] if x else "Selecione...",
                                    key=f"veiculo_{sol.id_solicitacao}"
                                )
                                
                                # Motoristas disponíveis
                                motoristas = db.query(Motorista).filter(Motorista.ativo == True).all()
                                if motoristas:
                                    motorista_options = [(m.id_motorista, m.nome) for m in motoristas]
                                    motorista_selected = st.selectbox(
                                        "Selecionar Motorista",
                                        options=motorista_options,
                                        format_func=lambda x: x[1] if x else "Selecione...",
                                        key=f"motorista_{sol.id_solicitacao}"
                                    )
                                    
                                    if st.button(f"Alocar #{sol.id_solicitacao}", key=f"allocate_{sol.id_solicitacao}"):
                                        if veiculo_selected and motorista_selected:
                                            sol.id_veiculo = veiculo_selected[0]
                                            sol.id_motorista = motorista_selected[0]
                                            db.commit()
                                            st.success("Recursos alocados com sucesso!")
                                            st.rerun()
                                        else:
                                            st.error("Selecione veículo e motorista.")
                        
                        # Marcar como concluído
                        if sol.status == "em andamento" and sol.id_veiculo:
                            if st.button(f"Marcar como Concluído #{sol.id_solicitacao}", key=f"complete_{sol.id_solicitacao}"):
                                sol.status = "concluído"
                                db.commit()
                                st.success("Solicitação marcada como concluída!")
                                st.rerun()
                    
                    if sol.observacoes_admin:
                        st.write(f"**Observações Admin:** {sol.observacoes_admin}")
        else:
            st.info("Nenhuma solicitação encontrada com os filtros aplicados.")
    
    finally:
        db.close()


def show_users_management():
    """Gerencia usuários."""
    st.subheader("Gestão de Usuários")
    
    # Criar novo usuário
    with st.expander("Criar Novo Usuário", expanded=False):
        with st.form("create_user"):
            nome = st.text_input("Nome Completo")
            email = st.text_input("Email")
            telefone = st.text_input("Telefone", placeholder="(XX) XXXXX-XXXX", help="Telefone para contato (opcional)")
            senha = st.text_input("Senha", type="password")
            perfil = st.selectbox("Perfil", ["user", "admin"])
            
            if st.form_submit_button("Criar Usuário"):
                if nome and email and senha:
                    try:
                        create_user(nome, email, senha, perfil, telefone)
                        st.success("Usuário criado com sucesso!")
                        st.rerun()
                    except ValueError as e:
                        st.error(str(e))
                else:
                    st.error("Preencha todos os campos obrigatórios.")
    
    # Listar usuários com funcionalidade de edição
    db = SessionLocal()
    try:
        usuarios = db.query(UsuarioTransp).all()
        
        if usuarios:
            for user in usuarios:
                with st.container():
                    # Container principal do usuário
                    col1, col2, col3, col4, col5 = st.columns([2, 1, 1, 1, 1])
                    
                    with col1:
                        st.write(f"**{user.nome}** ({user.email})")
                        if user.fone:
                            st.write(f"📞 {user.fone}")
                    
                    with col2:
                        st.write(f"Perfil: {user.perfil.title()}")
                    
                    with col3:
                        status_color = "🟢" if user.status == "ativo" else "🔴"
                        st.write(f"{status_color} {user.status.title()}")
                    
                    with col4:
                        if user.ultimo_login:
                            st.write(f"Último login: {user.ultimo_login.strftime('%d/%m/%Y')}")
                    
                    with col5:
                        # Botão de editar
                        if st.button("✏️ Editar", key=f"edit_{user.id}", help="Editar usuário"):
                            st.session_state[f"editing_user_{user.id}"] = True
                    
                    # Formulário de edição inline
                    if st.session_state.get(f"editing_user_{user.id}", False):
                        st.markdown("---")
                        st.markdown("### ✏️ Editar Usuário")
                        
                        with st.form(f"edit_user_{user.id}"):
                            col_edit1, col_edit2 = st.columns(2)
                            
                            with col_edit1:
                                novo_perfil = st.selectbox(
                                    "Perfil",
                                    ["user", "admin"],
                                    index=0 if user.perfil == "user" else 1,
                                    key=f"perfil_{user.id}"
                                )
                            
                            with col_edit2:
                                novo_status = st.selectbox(
                                    "Status",
                                    ["ativo", "inativo"],
                                    index=0 if user.status == "ativo" else 1,
                                    key=f"status_{user.id}"
                                )
                            
                            # Campo de telefone
                            novo_telefone = st.text_input(
                                "Telefone",
                                value=user.fone or "",
                                placeholder="(XX) XXXXX-XXXX",
                                help="Telefone para contato (opcional)",
                                key=f"telefone_{user.id}"
                            )
                            
                            col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])
                            
                            with col_btn1:
                                if st.form_submit_button("💾 Salvar", type="primary"):
                                    try:
                                        # Atualizar usuário no banco
                                        user.perfil = novo_perfil
                                        user.status = novo_status
                                        user.fone = novo_telefone.strip() if novo_telefone else None
                                        user.atualizado_em = datetime.now()
                                        
                                        db.commit()
                                        st.success("✅ Usuário atualizado com sucesso!")
                                        
                                        # Limpar estado de edição
                                        st.session_state[f"editing_user_{user.id}"] = False
                                        st.rerun()
                                        
                                    except Exception as e:
                                        st.error(f"❌ Erro ao atualizar usuário: {str(e)}")
                                        db.rollback()
                            
                            with col_btn2:
                                if st.form_submit_button("❌ Cancelar"):
                                    st.session_state[f"editing_user_{user.id}"] = False
                                    st.rerun()
                        
                        st.markdown("---")
                    
                    st.divider()
        else:
            st.info("Nenhum usuário encontrado.")
    
    finally:
        db.close()


def show_vehicles_management():
    """Gerencia veículos."""
    st.subheader("Gestão de Veículos")
    
    # Criar novo veículo
    with st.expander("Adicionar Novo Veículo", expanded=False):
        with st.form("create_vehicle"):
            nome = st.text_input("Nome do Veículo")
            placa = st.text_input("Placa")
            tipo_veiculo = st.selectbox("Tipo", ["Caminhão", "Van", "Ambulância", "Ônibus", "Carro"])
            capacidade = st.number_input("Capacidade de Passageiros", min_value=1, max_value=50)
            quilometragem = st.number_input("Quilometragem Atual", min_value=0)
            
            if st.form_submit_button("Adicionar Veículo"):
                if nome and placa:
                    try:
                        veiculo = Veiculo(
                            nome=nome,
                            placa=placa,
                            tipo_veiculo=tipo_veiculo,
                            capacidade_passageiros=capacidade,
                            quilometragem_atual=quilometragem
                        )
                        db = SessionLocal()
                        db.add(veiculo)
                        db.commit()
                        db.close()
                        st.success("Veículo adicionado com sucesso!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Erro ao adicionar veículo: {e}")
                else:
                    st.error("Preencha nome e placa.")
    
    # Listar veículos
    db = SessionLocal()
    try:
        veiculos = db.query(Veiculo).all()
        
        if veiculos:
            for veiculo in veiculos:
                with st.container():
                    col0, col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 1, 1])
                    with col0:
                        st.write(f"**{veiculo.nome}** - {veiculo.placa}")
                    with col1:                        
                        st.write(f"Tipo: {veiculo.tipo_veiculo}")
                    with col2:
                        st.write(f"Capacidade: {veiculo.capacidade_passageiros}")
                    with col3:
                        st.write(f"KM: {veiculo.quilometragem_atual or 0}")
                    with col4:
                        status_color = "🟢" if veiculo.ativo else "🔴"
                        st.write(f"{status_color} {'Ativo' if veiculo.ativo else 'Inativo'}")
                    with col5:
                        # Botão Editar veículo
                        if st.button(f"✏️ Editar Veículo", 
                                   key=f"edit_veiculo_{veiculo.id_veiculo}",
                                   help="Editar dados do veículo"):
                            # Armazenar ID do veículo para edição
                            st.session_state[f"editing_veiculo_{veiculo.id_veiculo}"] = True
                            st.rerun()
                    
                # Formulário de edição inline (aparece imediatamente após o veículo)
                if st.session_state.get(f"editing_veiculo_{veiculo.id_veiculo}", False):
                    st.write("---")
                    with st.expander(f"✏️ Editando: {veiculo.nome}", expanded=True):
                        with st.form(f"edit_veiculo_form_{veiculo.id_veiculo}"):
                            # Campos pré-preenchidos com dados atuais
                            nome_edit = st.text_input(
                                "Nome do Veículo", 
                                value=veiculo.nome,
                                key=f"nome_edit_{veiculo.id_veiculo}"
                            )
                            placa_edit = st.text_input(
                                "Placa", 
                                value=veiculo.placa,
                                key=f"placa_edit_{veiculo.id_veiculo}"
                            )
                            tipo_veiculo_edit = st.selectbox(
                                "Tipo", 
                                ["Caminhão", "Van", "Ambulância", "Ônibus", "Carro"],
                                index=["Caminhão", "Van", "Ambulância", "Ônibus", "Carro"].index(veiculo.tipo_veiculo),
                                key=f"tipo_veiculo_edit_{veiculo.id_veiculo}"
                            )
                            capacidade_edit = st.number_input(
                                "Capacidade de Passageiros", 
                                min_value=1, 
                                max_value=50,
                                value=veiculo.capacidade_passageiros,
                                key=f"capacidade_edit_{veiculo.id_veiculo}"
                            )
                            quilometragem_edit = st.number_input(
                                "Quilometragem Atual", 
                                min_value=0,
                                value=veiculo.quilometragem_atual or 0,
                                key=f"quilometragem_edit_{veiculo.id_veiculo}"
                            )
                            ativo_edit = st.checkbox(
                                "Veículo Ativo", 
                                value=veiculo.ativo,
                                key=f"ativo_edit_{veiculo.id_veiculo}"
                            )
                            
                            # Botões de ação
                            col_save, col_cancel = st.columns(2)
                            
                            with col_save:
                                if st.form_submit_button("💾 Salvar Alterações", use_container_width=True):
                                    if nome_edit and placa_edit:
                                        try:
                                            # Atualizar dados do veículo
                                            veiculo.nome = nome_edit
                                            veiculo.placa = placa_edit
                                            veiculo.tipo_veiculo = tipo_veiculo_edit
                                            veiculo.capacidade_passageiros = capacidade_edit
                                            veiculo.quilometragem_atual = quilometragem_edit
                                            veiculo.ativo = ativo_edit
                                            veiculo.atualizado_em = datetime.now()
                                            
                                            db.commit()
                                            st.success("Veículo atualizado com sucesso!")
                                            
                                            # Limpar estado de edição
                                            st.session_state[f"editing_veiculo_{veiculo.id_veiculo}"] = False
                                            st.rerun()
                                        except Exception as e:
                                            st.error(f"Erro ao atualizar veículo: {e}")
                                    else:
                                        st.error("Preencha nome e placa.")
                            
                            with col_cancel:
                                if st.form_submit_button("❌ Cancelar", use_container_width=True):
                                    # Limpar estado de edição
                                    st.session_state[f"editing_veiculo_{veiculo.id_veiculo}"] = False
                                    st.rerun()            
                st.divider()
        else:
            st.info("Nenhum veículo encontrado.")
    
    finally:
        db.close()


def show_drivers_management():
    """Gerencia motoristas."""
    st.subheader("Gestão de Motoristas")
    
    # Criar novo motorista
    with st.expander("Adicionar Novo Motorista", expanded=False):
        with st.form("create_driver"):
            nome = st.text_input("Nome Completo")
            cnh_numero = st.text_input("Número da CNH")
            cnh_categoria = st.selectbox("Categoria da CNH", ["A", "B", "C", "D", "E"])
            telefone = st.text_input("Telefone")
            disponibilidade = st.selectbox("Disponibilidade", ["Disponível", "Ocupado", "Férias"])
            
            if st.form_submit_button("Adicionar Motorista"):
                if nome and cnh_numero:
                    try:
                        motorista = Motorista(
                            nome=nome,
                            cnh_numero=cnh_numero,
                            cnh_categoria=cnh_categoria,
                            telefone=telefone,
                            disponibilidade=disponibilidade
                        )
                        db = SessionLocal()
                        db.add(motorista)
                        db.commit()
                        db.close()
                        st.success("Motorista adicionado com sucesso!")
                        st.rerun()
                    except Exception as e:
                        st.error(f"Erro ao adicionar motorista: {e}")
                else:
                    st.error("Preencha nome e número da CNH.")
    
    # Listar motoristas
    db = SessionLocal()
    try:
        motoristas = db.query(Motorista).all()
        
        if motoristas:
            for motorista in motoristas:
                with st.container():
                    col0, col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 1, 1, 1])
                    with col0:
                        st.write(f"**{motorista.nome}**")
                    with col1:                        
                        st.write(f"CNH: {motorista.cnh_numero} ({motorista.cnh_categoria})")
                    with col2:
                        st.write(f"Telefone: {motorista.telefone or 'N/A'}")
                    with col3:
                        st.write(f"Disponibilidade: {motorista.disponibilidade}")
                    with col4:
                        status_color = "🟢" if motorista.ativo else "🔴"
                        st.write(f"{status_color} {'Ativo' if motorista.ativo else 'Inativo'}")
                    with col5:
                        # Botão Editar motorista
                        if st.button(f"✏️ Editar motorista", 
                                    key=f"edit_motorista_{motorista.id_motorista}",
                                    help="Editar dados do motorista"):
                            # Armazenar ID do motorista para edição
                            st.session_state[f"editing_motorista_{motorista.id_motorista}"] = True
                            st.rerun()
                    
                # Formulário de edição inline (aparece imediatamente após o motorista)
                if st.session_state.get(f"editing_motorista_{motorista.id_motorista}", False):
                    st.write("---")
                    with st.expander(f"✏️ Editando: {motorista.nome}", expanded=True):
                        with st.form(f"edit_motorista_form_{motorista.id_motorista}"):
                            # Campos pré-preenchidos com dados atuais
                            nome_edit = st.text_input(
                                "Nome Completo", 
                                value=motorista.nome,
                                key=f"nome_edit_{motorista.id_motorista}"
                            )
                            cnh_numero_edit = st.text_input(
                                "Número da CNH", 
                                value=motorista.cnh_numero,
                                key=f"cnh_numero_edit_{motorista.id_motorista}"
                            )
                            cnh_categoria_edit = st.selectbox(
                                "Categoria da CNH", 
                                ["A", "B", "C", "D", "E"],
                                index=["A", "B", "C", "D", "E"].index(motorista.cnh_categoria),
                                key=f"cnh_categoria_edit_{motorista.id_motorista}"
                            )
                            telefone_edit = st.text_input(
                                "Telefone", 
                                value=motorista.telefone or "",
                                key=f"telefone_edit_{motorista.id_motorista}"
                            )
                            disponibilidade_edit = st.selectbox(
                                "Disponibilidade", 
                                ["Disponível", "Ocupado", "Férias"],
                                index=["Disponível", "Ocupado", "Férias"].index(motorista.disponibilidade),
                                key=f"disponibilidade_edit_{motorista.id_motorista}"
                            )
                            ativo_edit = st.checkbox(
                                "Motorista Ativo", 
                                value=motorista.ativo,
                                key=f"ativo_edit_{motorista.id_motorista}"
                            )
                            
                            # Botões de ação
                            col_save, col_cancel = st.columns(2)
                            
                            with col_save:
                                if st.form_submit_button("💾 Salvar Alterações", use_container_width=True):
                                    if nome_edit and cnh_numero_edit:
                                        try:
                                            # Atualizar dados do motorista
                                            motorista.nome = nome_edit
                                            motorista.cnh_numero = cnh_numero_edit
                                            motorista.cnh_categoria = cnh_categoria_edit
                                            motorista.telefone = telefone_edit
                                            motorista.disponibilidade = disponibilidade_edit
                                            motorista.ativo = ativo_edit
                                            motorista.atualizado_em = datetime.now()
                                            
                                            db.commit()
                                            st.success("Motorista atualizado com sucesso!")
                                            
                                            # Limpar estado de edição
                                            st.session_state[f"editing_motorista_{motorista.id_motorista}"] = False
                                            st.rerun()
                                        except Exception as e:
                                            st.error(f"Erro ao atualizar motorista: {e}")
                                    else:
                                        st.error("Preencha nome e número da CNH.")
                            
                            with col_cancel:
                                if st.form_submit_button("❌ Cancelar", use_container_width=True):
                                    # Limpar estado de edição
                                    st.session_state[f"editing_motorista_{motorista.id_motorista}"] = False
                                    st.rerun()
                    
                st.divider()
        else:
            st.info("Nenhum motorista encontrado.")
    
    finally:
        db.close()


def show_locations_management():
    """Gerencia locais."""
    st.subheader("🏥 Gestão de Locais")
    
    # Botões de ação rápida
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        st.markdown("### 📍 Cadastro de Locais")
        #st.info("💡 **Dica:** Cadastre todos os locais do hospital para permitir solicitações de transporte.")
    
    with col2:
        if st.button("➕ Novo Local", type="primary", use_container_width=True, help="Clique para adicionar um novo local"):
            st.session_state.show_location_form = True
    
    with col3:
        if st.button("📋 Ver Todos", use_container_width=True, help="Visualizar todos os locais cadastrados"):
            st.session_state.show_location_list = True
    
    # Criar novo local
    if st.session_state.get('show_location_form', False):
        st.markdown("---")
        with st.container():
            st.markdown("### ➕ Adicionar Novo Local")
            with st.form("create_location", clear_on_submit=True):
                hospital = st.text_input("Hospital", placeholder="Nome do hospital")
                nome = st.text_input("Nome do Local", placeholder="Ex: Pronto Socorro, UTI, Ambulatório")
                endereco = st.text_input("Endereço", placeholder="Endereço completo")
                telefone = st.text_input("Telefone", placeholder="(00) 0000-0000")
                observacoes = st.text_area("Observações", placeholder="Informações adicionais sobre o local")
                
                col_submit1, col_submit2 = st.columns([1, 1])
                with col_submit1:
                    if st.form_submit_button("✅ Adicionar Local", type="primary", use_container_width=True):
                        if hospital and nome:
                            try:
                                local = Local(
                                    hospital=hospital,
                                    nome=nome,
                                    endereco=endereco if endereco else None,
                                    telefone=telefone if telefone else None,
                                    observacoes=observacoes if observacoes else None
                                )
                                db = SessionLocal()
                                db.add(local)
                                db.commit()
                                db.close()
                                st.success("✅ Local adicionado com sucesso!")
                                st.session_state.show_location_form = False
                                st.rerun()
                            except Exception as e:
                                st.error(f"❌ Erro ao adicionar local: {e}")
                        else:
                            st.error("❌ Preencha hospital e nome do local.")
                with col_submit2:
                    if st.form_submit_button("❌ Cancelar", use_container_width=True):
                        st.session_state.show_location_form = False
                        st.rerun()
    
    # Listar locais
    db = SessionLocal()
    try:
        locais = db.query(Local).order_by(Local.hospital, Local.nome).all()
        
        if locais:
            #st.markdown("### 📍 Locais Cadastrados")
            
            # Filtros
            col1, col2 = st.columns(2)
            with col1:
                hospital_filter = st.selectbox(
                    "Filtrar por Hospital",
                    ["Todos"] + list(set([l.hospital for l in locais]))
                )
            with col2:
                search_term = st.text_input("Buscar local", placeholder="Digite o nome do local")
            
            # Aplicar filtros
            filtered_locais = locais
            if hospital_filter != "Todos":
                filtered_locais = [l for l in filtered_locais if l.hospital == hospital_filter]
            if search_term:
                filtered_locais = [l for l in filtered_locais if search_term.lower() in l.nome.lower()]
            
            # Exibir locais
            for local in filtered_locais:
                with st.container():
                    col1, col2, col3, col4, col5, col6 = st.columns([2, 1, 2, 1,1,1])
                    
                    with col1:
                        st.write(f"**{local.nome}**")
                    
                    with col2:
                        st.write(f"🏥 {local.hospital}")
                    
                    with col3:
                        if local.endereco and local.telefone is not None:
                            st.write(f"📍 {local.endereco} - 📞 {local.telefone}")
                        else:
                            st.write("📍 Sem dados - Não cadastrado")
                    
                    with col4:
                        if local.observacoes:
                            st.write(f"📝 {local.observacoes[:50]}{'...' if len(local.observacoes) > 50 else ''}")
                        else:
                            st.write("📝 Sem observações")
                    
                    with col5:
                        st.write(f"📅 {local.criado_em.strftime('%d/%m/%Y')}")
                    
                    with col6:
                        status_color = "🟢" if local.ativo else "🔴"
                        st.write(f"{status_color} {'Ativo' if local.ativo else 'Inativo'}")
                    
                    st.divider()
        else:
            st.info("Nenhum local cadastrado.")
            st.warning("⚠️ É necessário cadastrar pelo menos um local para criar solicitações de transporte.")
    
    finally:
        db.close()


def show_sectors_management():
    """Gerencia setores."""
    st.subheader("🏢 Gestão de Setores")
    
    # Botões de ação rápida
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        st.markdown("### 🏢 Cadastro de Setores")
        st.info("💡 **Dica:** Cadastre os setores do hospital para melhor organização das solicitações.")
    
    with col2:
        if st.button("➕ Novo Setor", type="primary", use_container_width=True, help="Clique para adicionar um novo setor"):
            st.session_state.show_sector_form = True
    
    with col3:
        if st.button("📋 Ver Todos", use_container_width=True, help="Visualizar todos os setores cadastrados"):
            st.session_state.show_sector_list = True
    
    # Criar novo setor
    if st.session_state.get('show_sector_form', False):
        st.markdown("---")
        with st.container():
            st.markdown("### ➕ Adicionar Novo Setor")
            with st.form("create_sector", clear_on_submit=True):
                setor_controle = st.text_input("Nome do Setor", placeholder="Ex: Recursos Humanos, TI, Administração")
                email_st = st.text_input("Email do Setor", placeholder="setor@hospital.com")
                
                col_submit1, col_submit2 = st.columns([1, 1])
                with col_submit1:
                    if st.form_submit_button("✅ Adicionar Setor", type="primary", use_container_width=True):
                        if setor_controle:
                            try:
                                setor = Setor(
                                    setor_controle=setor_controle,
                                    email_st=email_st if email_st else None
                                )
                                db = SessionLocal()
                                db.add(setor)
                                db.commit()
                                db.close()
                                st.success("✅ Setor adicionado com sucesso!")
                                st.session_state.show_sector_form = False
                                st.rerun()
                            except Exception as e:
                                st.error(f"❌ Erro ao adicionar setor: {e}")
                        else:
                            st.error("❌ Preencha o nome do setor.")
                with col_submit2:
                    if st.form_submit_button("❌ Cancelar", use_container_width=True):
                        st.session_state.show_sector_form = False
                        st.rerun()
    
    # Listar setores
    db = SessionLocal()
    try:
        setores = db.query(Setor).order_by(Setor.setor_controle).all()
        
        if setores:
            st.markdown("### 🏢 Setores Cadastrados")
            
            # Busca
            search_term = st.text_input("Buscar setor", placeholder="Digite o nome do setor")
            
            # Aplicar filtro de busca
            filtered_setores = setores
            if search_term:
                filtered_setores = [s for s in filtered_setores if search_term.lower() in s.setor_controle.lower()]
            
            # Exibir setores
            for setor in filtered_setores:
                with st.container():
                    col1, col2, col3, col4 = st.columns([3, 2, 1, 1])
                    
                    with col1:
                        st.write(f"**{setor.setor_controle}**")
                        if setor.email_st:
                            st.write(f"📧 {setor.email_st}")
                    
                    with col2:
                        # Contar solicitações do setor
                        solicitacoes_count = db.query(Solicitacao).filter(Solicitacao.id_setor == setor.id).count()
                        st.write(f"📋 {solicitacoes_count} solicitação(ões)")
                    
                    with col3:
                        st.write(f"📅 {setor.data_criacao.strftime('%d/%m/%Y')}")
                    
                    with col4:
                        status_color = "🟢" if setor.ativo else "🔴"
                        st.write(f"{status_color} {'Ativo' if setor.ativo else 'Inativo'}")
                    
                    st.divider()
        else:
            st.info("Nenhum setor cadastrado.")
            st.warning("⚠️ É recomendado cadastrar setores para melhor organização das solicitações.")
    
    finally:
        db.close()


def show_historico_management():
    """Gerencia histórico de transportes."""
    st.subheader("📚 Gestão de Histórico de Transportes")
    
    # Sub-tabs para diferentes funcionalidades
    tab_historico, tab_cadastro, tab_estatisticas = st.tabs([
        "📋 Visualizar Histórico", "➕ Cadastrar Histórico", "📊 Estatísticas"
    ])
    
    with tab_historico:
        show_historico_list()
    
    with tab_cadastro:
        show_historico_form()
    
    with tab_estatisticas:
        show_historico_statistics()


def show_historico_list():
    """Exibe lista do histórico de transportes."""
    st.subheader("📋 Histórico de Transportes")
    
    # Buscar histórico para obter destinos distintos (necessário antes dos filtros)
    db_temp = SessionLocal()
    try:
        # Buscar todos os destinos distintos para o selectbox
        destinos_distintos = db_temp.query(HistoricoTransp.destino).distinct().order_by(HistoricoTransp.destino).all()
        destinos_lista = ["Todos"] + [destino[0] for destino in destinos_distintos if destino[0] and destino[0].strip()]
    except Exception as e:
        # Em caso de erro, usar lista vazia
        destinos_lista = ["Todos"]
    finally:
        db_temp.close()
    
    # Filtros
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        filtro_data_inicio = st.date_input(
            "Data Início",
            value=date.today().replace(day=1),
            format="DD/MM/YYYY",
            help="Data inicial para o histórico",
            key="historico_filtro_data_inicio"
        )
    
    with col2:
        filtro_data_fim = st.date_input(
            "Data Fim",
            value=date.today(),
            format="DD/MM/YYYY",
            help="Data final para o histórico",
            key="historico_filtro_data_fim"
        )
    
    with col3:
        filtro_status = st.selectbox(
            "Status",
            ["Todos", "PENDENTE DE ACEITE", "AGUARDANDO", "EM_ANDAMENTO", "CONCLUÍDO", "CANCELADO"],
            help="Filtrar por status",
            key="historico_filtro_status"
        )
    
    with col4:
        filtro_motorista = st.text_input(
            "Motorista",
            placeholder="Nome do motorista",
            help="Filtrar por motorista",
            key="historico_filtro_motorista"
        )
    
    # Segunda linha de filtros (Destino)
    #col5 = st.columns(1)[0]
    with col5:
        filtro_destino = st.selectbox(
            "Destino",
            destinos_lista,
            help="Filtrar por destino",
            key="historico_filtro_destino"
        )
    
    # Buscar histórico
    db = SessionLocal()
    try:
        query = db.query(HistoricoTransp).filter(
            HistoricoTransp.data >= filtro_data_inicio,
            HistoricoTransp.data <= filtro_data_fim
        )
        
        if filtro_status != "Todos":
            query = query.filter(HistoricoTransp.status == filtro_status)
        
        if filtro_motorista:
            query = query.filter(HistoricoTransp.motorista.ilike(f"%{filtro_motorista}%"))
        
        if filtro_destino != "Todos":
            query = query.filter(HistoricoTransp.destino == filtro_destino)
        
        historicos = query.order_by(HistoricoTransp.data.desc(), HistoricoTransp.hora_saida.desc()).all()
        
        if historicos:
            st.markdown(f"### 📊 Encontrados {len(historicos)} registros")
            
            # Função auxiliar para calcular diferença em minutos
            def calcular_tempo_minutos(hora_saida, hora_retorno):
                """Calcula a diferença em minutos entre hora_saida e hora_retorno."""
                if not hora_retorno:
                    return "N/A"
                
                # Criar objetos datetime para calcular a diferença
                # Usamos uma data base (2000-01-01) apenas para cálculo
                data_base = datetime(2000, 1, 1).date()
                dt_saida = datetime.combine(data_base, hora_saida)
                dt_retorno = datetime.combine(data_base, hora_retorno)
                
                # Se o retorno for anterior à saída, assume-se que passou da meia-noite
                if dt_retorno < dt_saida:
                    dt_retorno += timedelta(days=1)
                
                diferenca = dt_retorno - dt_saida
                minutos = int(diferenca.total_seconds() / 60)
                
                return f"{minutos} min"
            
            # Preparar dados para DataFrame
            dados_historico = []
            for hist in historicos:
                # Mapear status com emojis
                status_emoji = {
                    "PENDENTE DE ACEITE": "🟡 PENDENTE",
                    "AGUARDANDO": "🟠 AGUARDANDO", 
                    "EM_ANDAMENTO": "🔵 EM ANDAMENTO",
                    "CONCLUÍDO": "🟢 CONCLUÍDO",
                    "CANCELADO": "🔴 CANCELADO"
                }.get(hist.status, f"⚪ {hist.status}")
                
                # Mapear prioridade com emojis
                prioridade_emoji = {
                    "BAIXA": "🟢 BAIXA",
                    "MÉDIA": "🟡 MÉDIA",
                    "ALTA": "🟠 ALTA",
                    "URGENTE": "🔴 URGENTE"
                }.get(hist.prioridade, f"⚪ {hist.prioridade}")
                
                # Calcular tempo em minutos
                tempo_minutos = calcular_tempo_minutos(hist.hora_saida, hist.hora_retorno)
                
                dados_historico.append({
                    "ID": f"#{hist.id_hist}",
                    "Solicitação": f"{hist.id_solicitacao_origem}",
                    "Data": hist.data.strftime('%d/%m/%Y'),
                    "Saída": hist.hora_saida.strftime('%H:%M'),
                    "Retorno": hist.hora_retorno.strftime('%H:%M') if hist.hora_retorno else "N/A",
                    "Tempo (min)": tempo_minutos,
                    "Setor": hist.setor,
                    "Destino": hist.destino,
                    "Veículo": hist.veiculo,
                    "Placa": hist.placa,
                    "Motorista": hist.motorista,
                    "Tipo": hist.tipo_transporte,
                    "Prioridade": prioridade_emoji,
                    "Status": status_emoji,
                    "Criado em": hist.criado_em.strftime('%d/%m/%Y %H:%M'),
                    "Observações": "Sim" if hist.observacao else "Não"
                })
            
            # Criar DataFrame
            df_historico = pd.DataFrame(dados_historico)
            
            # Configurar colunas para exibição
            colunas_principais = [
                "Solicitação", "Data", "Saída", "Retorno", "Tempo (min)",
                "Setor", "Destino", "Veículo","Placa", "Motorista", 
                "Tipo", "Prioridade", "Status"
            ]
            
            # Exibir DataFrame com configurações
            st.dataframe(
                df_historico[colunas_principais],
                use_container_width=True,
                hide_index=True,
                height=400
            )
            
            # Opções de visualização
            col1, col2, col3 = st.columns([1, 1, 2])
                    
            with col1:
                if st.button("📊 Ver Todas as Colunas", key="show_all_cols_hist"):
                    st.session_state.show_all_columns_hist = not st.session_state.get('show_all_columns_hist', False)
                    st.rerun()
                    
            with col2:
                if st.button("📊 Exportar Excel", key="export_hist_excel"):
                    try:
                        # Criar arquivo Excel em memória
                        from io import BytesIO
                        import openpyxl
                        from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
                        from openpyxl.utils.dataframe import dataframe_to_rows
                        
                        # Criar workbook
                        wb = openpyxl.Workbook()
                        ws = wb.active
                        ws.title = "Histórico de Transporte"
                        
                        # Adicionar dados do DataFrame
                        for r in dataframe_to_rows(df_historico, index=False, header=True):
                            ws.append(r)
                        
                        # Formatação do cabeçalho
                        header_font = Font(bold=True, color="FFFFFF")
                        header_fill = PatternFill(start_color="366092", end_color="366092", fill_type="solid")
                        header_alignment = Alignment(horizontal="center", vertical="center")
                        
                        # Aplicar formatação ao cabeçalho
                        for cell in ws[1]:
                            cell.font = header_font
                            cell.fill = header_fill
                            cell.alignment = header_alignment
                        
                        # Formatação das células de dados
                        data_alignment = Alignment(horizontal="left", vertical="center")
                        border = Border(
                            left=Side(style='thin'),
                            right=Side(style='thin'),
                            top=Side(style='thin'),
                            bottom=Side(style='thin')
                        )
                        
                        # Aplicar formatação às células de dados
                        for row in ws.iter_rows(min_row=2):
                            for cell in row:
                                cell.alignment = data_alignment
                                cell.border = border
                        
                        # Ajustar largura das colunas
                        column_widths = {
                            'A': 15,  # Solicitação
                            'B': 12,  # Data
                            'C': 10,  # Saída
                            'D': 10,  # Retorno
                            'E': 12,  # Tempo (min)
                            'F': 20,  # Setor
                            'G': 25,  # Destino
                            'H': 20,  # Veículo
                            'I': 20,  # Motorista
                            'J': 15,  # Tipo
                            'K': 12,  # Prioridade
                            'L': 15   # Status
                        }
                        
                        for col, width in column_widths.items():
                            ws.column_dimensions[col].width = width
                        
                        # Adicionar filtros automáticos
                        ws.auto_filter.ref = ws.dimensions
                        
                        # Salvar em BytesIO
                        excel_buffer = BytesIO()
                        wb.save(excel_buffer)
                        excel_buffer.seek(0)
                        
                        st.download_button(
                            label="📥 Download Excel",
                            data=excel_buffer.getvalue(),
                            file_name=f"historico_transporte_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
                            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                        )
                        
                    except ImportError:
                        st.error("❌ Biblioteca 'openpyxl' não encontrada. Execute: pip install openpyxl")
                    except Exception as e:
                        st.error(f"❌ Erro ao gerar Excel: {str(e)}")
                    
            with col3:
                st.caption(f"💡 Clique em 'Ver Todas as Colunas' para exibir observações e data de criação")
            
            # Exibir todas as colunas se solicitado
            if st.session_state.get('show_all_columns_hist', False):
                st.markdown("#### 📋 Visualização Completa")
                st.dataframe(
                    df_historico,
                    use_container_width=True,
                    hide_index=True,
                    height=400
                )
            
            # Estatísticas rápidas
            st.markdown("#### 📈 Estatísticas Rápidas")
            col1, col2, col3, col4 = st.columns(4)
                        
            with col1:
                st.metric("Total de Registros", len(df_historico))
                        
            with col2:
                status_counts = df_historico['Status'].value_counts()
                st.metric("Status Mais Comum", status_counts.index[0] if len(status_counts) > 0 else "N/A")
            
            with col3:
                prioridade_counts = df_historico['Prioridade'].value_counts()
                st.metric("Prioridade Mais Comum", prioridade_counts.index[0] if len(prioridade_counts) > 0 else "N/A")
            
            with col4:
                motorista_counts = df_historico['Motorista'].value_counts()
                st.metric("Motorista Mais Ativo", motorista_counts.index[0] if len(motorista_counts) > 0 else "N/A")
            
            # Função auxiliar para converter tempo string para número
            def tempo_para_minutos(tempo_str):
                """Converte string 'X min' ou 'N/A' para número de minutos."""
                if pd.isna(tempo_str) or tempo_str == "N/A" or not tempo_str:
                    return None
                try:
                    # Remove espaços e "min", extrai apenas o número
                    numero = str(tempo_str).replace("min", "").strip()
                    return float(numero)
                except (ValueError, AttributeError):
                    return None
            
            # Adicionar coluna numérica para cálculos
            df_historico['Tempo_minutos'] = df_historico['Tempo (min)'].apply(tempo_para_minutos)
            
            # Filtrar apenas registros com tempo válido (otimização: calcular uma vez)
            df_com_tempo = df_historico[df_historico['Tempo_minutos'].notna()]
            
            # Criar gráficos de média de tempo
            if len(df_com_tempo) > 0:
                st.markdown("---")
                col_graf1, col_graf2 = st.columns(2)
                
                with col_graf1:
                    # Gráfico de média de tempo por Destino
                    media_por_destino = df_com_tempo.groupby('Destino')['Tempo_minutos'].mean().sort_values(ascending=False)
                    
                    if len(media_por_destino) > 0:
                        # Criar gráfico horizontal com Plotly
                        fig_destino = go.Figure(data=[
                            go.Bar(
                                y=media_por_destino.index.tolist(),
                                x=media_por_destino.values.tolist(),
                                orientation='h',
                                marker_color='#dc3545',  # Vermelho conforme imagem
                                text=[f"{valor:.1f} min" for valor in media_por_destino.values],
                                textposition='outside',
                            )
                        ])
                        
                        fig_destino.update_layout(
                            title="Destino",
                            xaxis_title="Média de Tempo (minutos)",
                            yaxis_title="",
                            height=max(300, len(media_por_destino) * 40),
                            showlegend=False,
                            margin=dict(l=150, r=50, t=50, b=20),
                            xaxis=dict(side='top', showgrid=True),  # Eixo X no topo
                            yaxis=dict(autorange='reversed', showgrid=False)  # Inverter ordem Y para maior valor no topo
                        )
                        
                        st.plotly_chart(fig_destino, use_container_width=True)
                    else:
                        st.info("Não há dados suficientes para calcular média por destino.")
                
                with col_graf2:
                    # Gráfico de média de tempo por Motorista
                    media_por_motorista = df_com_tempo.groupby('Motorista')['Tempo_minutos'].mean().sort_values(ascending=False)
                    
                    if len(media_por_motorista) > 0:
                        # Criar gráfico horizontal com Plotly
                        fig_motorista = go.Figure(data=[
                            go.Bar(
                                y=media_por_motorista.index.tolist(),
                                x=media_por_motorista.values.tolist(),
                                orientation='h',
                                marker_color='#dc3545',  # Vermelho conforme imagem
                                text=[f"{valor:.1f} min" for valor in media_por_motorista.values],
                                textposition='outside',
                            )
                        ])
                        
                        fig_motorista.update_layout(
                            title="Motorista",
                            xaxis_title="Média de Tempo (minutos)",
                            yaxis_title="",
                            height=max(300, len(media_por_motorista) * 40),
                            showlegend=False,
                            margin=dict(l=150, r=50, t=50, b=20),
                            xaxis=dict(side='top', showgrid=True),  # Eixo X no topo
                            yaxis=dict(autorange='reversed', showgrid=False)  # Inverter ordem Y para maior valor no topo
                        )
                        
                        st.plotly_chart(fig_motorista, use_container_width=True)
                    else:
                        st.info("Não há dados suficientes para calcular média por motorista.")
                
        else:
            st.info("Nenhum histórico encontrado com os filtros aplicados.")
    
    finally:
        db.close()


def show_historico_form():
    """Formulário para cadastrar histórico de transporte."""
    st.subheader("➕ Cadastrar Histórico de Transporte")
    
    # Inicializar variável solicitacao como None
    solicitacao = None
    
    # Buscar solicitações não pendentes
    db = SessionLocal()
    try:
        # Filtrar solicitações não pendentes (incluindo "concluído") com JOIN para setor
        solicitacoes_nao_pendentes = db.query(Solicitacao).join(Setor, Solicitacao.id_setor == Setor.id).filter(
            Solicitacao.status.in_(["em andamento", "concluído", "recusado"])
        ).order_by(Solicitacao.data_embarque.desc(), Solicitacao.criado_em.desc()).all()
        
        # Se não há solicitações, oferecer para criar algumas de teste
        if not solicitacoes_nao_pendentes:
            st.markdown("### 🧪 Criar Solicitações de Teste")
            if st.button("➕ Criar Solicitações de Teste", help="Cria algumas solicitações de exemplo para testar"):
                try:
                    # Buscar setor e usuário existentes
                    setor_teste = db.query(Setor).first()
                    usuario_teste = db.query(UsuarioTransp).first()
                    
                    if setor_teste and usuario_teste:
                        # Criar solicitações de teste
                        solicitacoes_teste = [
                            Solicitacao(
                                id_setor=setor_teste.id,
                                tipo_transporte="AMBULÂNCIA",
                                passageiro="João Silva",
                                telefone="(11) 99999-9999",
                                qtd_pessoas=1,
                                data_embarque=date.today(),
                                hora_embarque=datetime.now().time(),
                                hora_retorno=(datetime.now() + timedelta(hours=2)).time(),
                                descricao="Transporte de emergência",
                                prioridade="ALTA",
                                status="em andamento",
                                id_usuario=usuario_teste.id,
                                nome_local_destino_livre="Hospital Central"
                            ),
                            Solicitacao(
                                id_setor=setor_teste.id,
                                tipo_transporte="VEÍCULO COMUM",
                                passageiro="Maria Santos",
                                telefone="(11) 88888-8888",
                                qtd_pessoas=2,
                                data_embarque=date.today(),
                                hora_embarque=datetime.now().time(),
                                descricao="Consulta médica",
                                prioridade="MÉDIA",
                                status="concluído",
                                id_usuario=usuario_teste.id,
                                nome_local_destino_livre="Clínica Especializada"
                            )
                        ]
                        
                        for sol in solicitacoes_teste:
                            db.add(sol)
                        db.commit()
                        
                        st.success("✅ Solicitações de teste criadas com sucesso!")
                        st.rerun()
                    else:
                        st.error("❌ É necessário ter pelo menos um setor e um usuário cadastrados.")
                        
                except Exception as e:
                    st.error(f"❌ Erro ao criar solicitações de teste: {str(e)}")
            
            st.markdown("---")
        
        # Opção para selecionar solicitação ou cadastro manual
        opcao_cadastro = st.radio(
            "Escolha uma opção:",
            ["📋 Selecionar Solicitação Existente", "✏️ Cadastro Manual"],
            help="Selecione uma solicitação para preencher automaticamente ou faça cadastro manual"
        )
        
        if opcao_cadastro == "📋 Selecionar Solicitação Existente":
            if not solicitacoes_nao_pendentes:
                st.warning("⚠️ Nenhuma solicitação não pendente encontrada.")
                st.info("💡 Cadastre solicitações primeiro ou use a opção de cadastro manual.")
                
                # Mostrar todas as solicitações para debug
                st.markdown("### 🔍 Debug: Todas as Solicitações")
                todas_solicitacoes = db.query(Solicitacao).all()
                if todas_solicitacoes:
                    for sol in todas_solicitacoes:
                        st.write(f"ID: {sol.id_solicitacao}, Status: {sol.status}, Passageiro: {sol.passageiro}")
                else:
                    st.write("Nenhuma solicitação encontrada no banco de dados.")
                return
            
            # Seleção de solicitação
            #st.markdown("### 📋 Selecionar Solicitação")
            
            # Mostrar lista de solicitações disponíveis (formato similar à aba Solicitações)
            st.markdown("### 📋 Solicitações Disponíveis para Histórico")
            
            #for sol in solicitacoes_nao_pendentes:
            #    with st.expander(f"Solicitação #{sol.id_solicitacao} - {sol.passageiro} ({sol.status.title()})"):
            #        col1, col2 = st.columns([2, 1])

            #        with col1:
            #            st.write(f"**Passageiro:** {sol.passageiro}")
            #            st.write(f"**Tipo:** {sol.tipo_transporte}")
            #            st.write(f"**Data/Hora:** {sol.data_embarque} às {sol.hora_embarque}")
            #            if sol.hora_retorno:
            #                st.write(f"**Retorno:** {sol.hora_retorno}")
            #            st.write(f"**Prioridade:** {sol.prioridade}")
            #            if sol.descricao:
            #                st.write(f"**Descrição:** {sol.descricao}")
                    
            #        with col2:
            #            st.write(f"**Status:** {sol.status.title()}")
            #            st.write(f"**Criado em:** {sol.criado_em.strftime('%d/%m/%Y %H:%M')}")
            #            if sol.observacoes_admin:
            #                st.write(f"**Observações Admin:** {sol.observacoes_admin}")
            
            st.divider()
            
            # Criar opções para o selectbox
            opcoes_solicitacoes = []
            for sol in solicitacoes_nao_pendentes:
                status_icon = {
                    "em andamento": "🔵",
                    "concluído": "🟢", 
                    "recusado": "🔴"
                }.get(sol.status, "⚪")
                
                # Determinar destino
                if sol.nome_local_destino_livre:
                    destino_texto = sol.nome_local_destino_livre
                elif sol.local_destino:
                    destino_texto = sol.local_destino.nome
                else:
                    destino_texto = "Destino não informado"
                
                opcao_texto = f"#{sol.id_solicitacao} - {sol.passageiro} → {destino_texto} ({status_icon} {sol.status.title()})"
                opcoes_solicitacoes.append((sol.id_solicitacao, opcao_texto))
            
            # Selectbox para escolher solicitação
            solicitacao_selecionada = st.selectbox(
                "Selecione a Solicitação:",
                options=[0] + [op[0] for op in opcoes_solicitacoes],
                format_func=lambda x: "Selecione uma solicitação..." if x == 0 else next(
                    op[1] for op in opcoes_solicitacoes if op[0] == x
                ),
                help="Escolha uma solicitação para preencher automaticamente os dados",
                key="historico_select_solicitacao"
            )
            
            # Verificar se há solicitação selecionada
            if solicitacao_selecionada and solicitacao_selecionada > 0:
                try:
                    # Buscar dados da solicitação selecionada
                    solicitacao = next(sol for sol in solicitacoes_nao_pendentes if sol.id_solicitacao == solicitacao_selecionada)
                    
                    # Preencher session_state com dados da solicitação
                    st.session_state.historico_data = solicitacao.data_embarque
                    st.session_state.historico_hora_saida = solicitacao.hora_embarque
                    st.session_state.historico_hora_retorno = solicitacao.hora_retorno if solicitacao.hora_retorno else None
                    st.session_state.historico_setor = solicitacao.setor.setor_controle if solicitacao.setor else ""
                    st.session_state.historico_prioridade = solicitacao.prioridade
                    st.session_state.historico_tipo = solicitacao.tipo_transporte
                    st.session_state.historico_destino = solicitacao.nome_local_destino_livre if solicitacao.nome_local_destino_livre else (solicitacao.local_destino.nome if solicitacao.local_destino else "")
                    st.session_state.historico_status = solicitacao.status
                    st.session_state.historico_descricao = solicitacao.descricao
                    st.session_state.historico_motorista = solicitacao.motorista.nome if solicitacao.motorista else ''
                    st.session_state.historico_veiculo = solicitacao.veiculo.nome + ' - ' + solicitacao.veiculo.placa if solicitacao.veiculo else ''
                    st.session_state.historico_placa = solicitacao.veiculo.placa if solicitacao.veiculo else ''
                    
                    
                except StopIteration:
                    st.error(f"❌ Solicitação ID {solicitacao_selecionada} não encontrada!")
                    solicitacao = None
            
        
        # Formulário de cadastro
        with st.expander("Formulário de Cadastro", expanded=True):
            
            # Seção de dados da solicitação selecionada (dentro do formulário)
            if solicitacao:
                st.markdown("### 📋 Dados da Solicitação Selecionada")
                
                # Checkbox para preenchimento automático
                col_checkbox, col_info = st.columns([1, 4])
                with col_checkbox:
                    auto_fill = st.checkbox(
                        "📋 Preencher Formulário",
                        help="Marcar para preencher automaticamente o formulário com os dados desta solicitação",
                        key="auto_fill_form"
                    )
                with col_info:
                    if auto_fill:
                        st.success("✅ Formulário será preenchido automaticamente")
                    else:
                        st.info("💡 Marque a opção para preencher o formulário automaticamente")
                
                # Layout em 4 colunas para melhor organização
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.write(f"**ID:** #{solicitacao.id_solicitacao}")
                    st.write(f"**Data:** {solicitacao.data_embarque.strftime('%d/%m/%Y')}")
                    st.write(f"**Hora Saída:** {solicitacao.hora_embarque.strftime('%H:%M')}")
                    if solicitacao.hora_retorno:
                        st.write(f"**Hora Retorno:** {solicitacao.hora_retorno.strftime('%H:%M')}")
                
                with col2:
                    st.write(f"**Setor:** {solicitacao.setor.setor_controle}")
                    st.write(f"**Destino:** {solicitacao.nome_local_destino_livre if solicitacao.nome_local_destino_livre else (solicitacao.local_destino.nome if solicitacao.local_destino else 'N/A')}")
                    st.write(f"**Prioridade:** {solicitacao.prioridade}")
                    st.write(f"**Tipo Transporte:** {solicitacao.tipo_transporte}")
                
                with col3:
                    st.write(f"**Observação:** {solicitacao.descricao if solicitacao.descricao else 'N/A'}")
                    st.write(f"**Veículo:** {solicitacao.veiculo.nome if solicitacao.veiculo else 'N/A'}")
                    st.write(f"**Placa:** {solicitacao.veiculo.placa if solicitacao.veiculo else 'N/A'}")
                    st.write(f"**Motorista:** {solicitacao.motorista.nome if solicitacao.motorista else 'N/A'}")
                
                with col4:
                    st.write(f"**Status:** {solicitacao.status.title()}")
                    st.write(f"**Passageiro:** {solicitacao.passageiro}")
                    if solicitacao.telefone:
                        st.write(f"**Telefone:** {solicitacao.telefone}")
                    st.write(f"**Criado em:** {solicitacao.criado_em.strftime('%d/%m/%Y %H:%M')}")
                
                st.divider()
        
            # Determinar valores padrão baseados no checkbox de preenchimento automático
            auto_fill_enabled = st.session_state.get('auto_fill_form', False)
            
            # Limpar session_state quando preenchimento automático é ativado
            if auto_fill_enabled and solicitacao:
                # Limpar chaves do formulário para forçar atualização
                form_keys = [
                    'historico_form_data', 'historico_form_hora_saida', 'historico_form_hora_retorno',
                    'historico_form_setor', 'historico_form_prioridade', 'historico_form_tipo',
                    'historico_form_veiculo', 'historico_form_placa', 'historico_form_motorista',
                    'historico_form_destino', 'historico_form_status', 'historico_form_observacao'
                ]
                for key in form_keys:
                    if key in st.session_state:
                        del st.session_state[key]
                
                # Forçar atualização dos valores no session_state
                st.session_state['historico_form_data'] = solicitacao.data_embarque
                st.session_state['historico_form_hora_saida'] = solicitacao.hora_embarque
                if solicitacao.hora_retorno:
                    st.session_state['historico_form_hora_retorno'] = solicitacao.hora_retorno
                st.session_state['historico_form_setor'] = solicitacao.setor.setor_controle if solicitacao.setor else ""
                st.session_state['historico_form_destino'] = solicitacao.nome_local_destino_livre if solicitacao.nome_local_destino_livre else (solicitacao.local_destino.nome if solicitacao.local_destino else "")
                st.session_state['historico_form_veiculo'] = solicitacao.veiculo.nome if solicitacao.veiculo else ""
                st.session_state['historico_form_placa'] = solicitacao.veiculo.placa if solicitacao.veiculo else ""
                st.session_state['historico_form_motorista'] = solicitacao.motorista.nome if solicitacao.motorista else ""
                st.session_state['historico_form_observacao'] = solicitacao.descricao if solicitacao.descricao else ""
            
            # Indicador visual quando preenchimento automático está ativo
            if auto_fill_enabled and solicitacao:
                st.info(f"🔄 **Preenchimento Automático Ativo** - Os campos serão preenchidos com os dados da solicitação #{solicitacao.id_solicitacao}")
            else:
                st.caption("💡 Marque 'Preencher Formulário' na seção acima para preenchimento automático")
            
            # Valores padrão para preenchimento automático
            if auto_fill_enabled and solicitacao:
                # Forçar preenchimento com dados da solicitação
                default_data = solicitacao.data_embarque
                default_hora_saida = solicitacao.hora_embarque
                default_hora_retorno = solicitacao.hora_retorno if solicitacao.hora_retorno else None
                default_setor = solicitacao.setor.setor_controle if solicitacao.setor else ""
                default_destino = solicitacao.nome_local_destino_livre if solicitacao.nome_local_destino_livre else (solicitacao.local_destino.nome if solicitacao.local_destino else "")
                default_prioridade = solicitacao.prioridade if solicitacao.prioridade else "MÉDIA"
                default_tipo = solicitacao.tipo_transporte if solicitacao.tipo_transporte else "VEÍCULO COMUM"
                default_status = "CONCLUÍDO"  # Status padrão para histórico
                default_veiculo = solicitacao.veiculo.nome if solicitacao.veiculo else ""
                default_placa = solicitacao.veiculo.placa if solicitacao.veiculo else ""
                default_motorista = solicitacao.motorista.nome if solicitacao.motorista else ""
                default_observacao = solicitacao.descricao if solicitacao.descricao else ""
            else:
                # Valores padrão normais
                default_data = st.session_state.get('historico_data', date.today())
                default_hora_saida = st.session_state.get('historico_hora_saida', datetime.now().time())
                default_hora_retorno = st.session_state.get('historico_hora_retorno')
                default_setor = st.session_state.get('historico_setor', '')
                default_destino = st.session_state.get('historico_destino', '')
                default_prioridade = st.session_state.get('historico_prioridade', 'MÉDIA')
                default_tipo = st.session_state.get('historico_tipo', 'VEÍCULO COMUM')
                default_status = st.session_state.get('historico_status', 'CONCLUÍDO')
                default_veiculo = st.session_state.get('historico_veiculo', '')
                default_placa = st.session_state.get('historico_placa', '')
                default_motorista = st.session_state.get('historico_motorista', '')
                default_observacao = st.session_state.get('historico_descricao', '')
            
            # Layout de 4 colunas conforme a primeira imagem
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                # Data do Transporte
                data = st.date_input(
                    "Data do Transporte *",
                    value=default_data,
                    format="DD/MM/YYYY",
                    help="Data em que o transporte foi realizado",
                    key="historico_form_data"
                )
                
                # Hora de Saída
                hora_saida = st.time_input(
                    "Hora de Saída *",
                    value=default_hora_saida,
                    help="Horário de saída do transporte",
                    key="historico_form_hora_saida"
                )
                
                # Hora de Retorno
                hora_retorno = st.time_input(
                    "Hora de Retorno",
                    value=default_hora_retorno,
                    help="Horário de retorno (opcional)",
                    key="historico_form_hora_retorno"
                )
                
            with col2:
                # Setor
                setor = st.text_input(
                    "Setor *",
                    value=default_setor,
                    placeholder="Nome do setor",
                    help="Setor que solicitou o transporte",
                    key="historico_form_setor"
                )
                
                # Prioridade
                prioridade_options = ["BAIXA", "MÉDIA", "ALTA", "URGENTE"]
                prioridade_index = prioridade_options.index(default_prioridade) if default_prioridade in prioridade_options else 1
                prioridade = st.selectbox(
                    "Prioridade *",
                    prioridade_options,
                    index=prioridade_index,
                    help="Prioridade do transporte",
                    key="historico_form_prioridade"
                )
                
                # Tipo de Transporte
                tipo_options = ["AMBULÂNCIA", "VEÍCULO COMUM", "MOTOCICLETA", "OUTRO"]
                # Mapear valores da solicitação para valores do histórico
                tipo_mapping = {
                    "Consulta": "VEÍCULO COMUM",
                    "Emergência": "AMBULÂNCIA", 
                    "Outros": "OUTRO",
                    "AMBULÂNCIA": "AMBULÂNCIA",
                    "VEÍCULO COMUM": "VEÍCULO COMUM",
                    "MOTOCICLETA": "MOTOCICLETA",
                    "OUTRO": "OUTRO"
                }
                tipo_mapeado = tipo_mapping.get(default_tipo, "VEÍCULO COMUM")
                tipo_index = tipo_options.index(tipo_mapeado) if tipo_mapeado in tipo_options else 1
                tipo_transporte = st.selectbox(
                    "Tipo de Transporte *",
                    tipo_options,
                    index=tipo_index,
                    help="Tipo de veículo utilizado",
                    key="historico_form_tipo"
                )
                
            with col3:
                # Veículo
                veiculo = st.text_input(
                    "Veículo *",
                    value=default_veiculo,
                    placeholder="Nome/Modelo do veículo",
                    help="Identificação do veículo",
                    key="historico_form_veiculo"
                )
                
                # Placa
                placa = st.text_input(
                    "Placa *",
                    value=default_placa,
                    placeholder="Placa do veículo",
                    help="Placa do veículo",
                    key="historico_form_placa"
                )
                
                # Motorista
                motorista = st.text_input(
                    "Motorista *",
                    value=default_motorista,
                    placeholder="Nome do motorista",
                    help="Nome do motorista responsável",
                    key="historico_form_motorista"
                )
            
            with col4:
                # Destino
                destino = st.text_input(
                    "Destino *",
                    value=default_destino,
                    placeholder="Local de destino",
                    help="Local para onde foi o transporte",
                    key="historico_form_destino"
                )
                
                # Status
                status_options = ["PENDENTE DE ACEITE", "AGUARDANDO", "EM_ANDAMENTO", "CONCLUÍDO", "CANCELADO"]
                # Mapear status da solicitação para status do histórico
                status_mapping = {
                    "em andamento": "EM_ANDAMENTO",
                    "concluído": "CONCLUÍDO",
                    "Concluído": "CONCLUÍDO",
                    "recusado": "CANCELADO",
                    "Recusado": "CANCELADO",
                    "aguardando": "AGUARDANDO",
                    "Aguardando": "AGUARDANDO"
                }
                status_mapeado = status_mapping.get(default_status, "CONCLUÍDO")
                status_index = status_options.index(status_mapeado) if status_mapeado in status_options else 3
                status = st.selectbox(
                    "Status *",
                    status_options,
                    index=status_index,
                    help="Status atual do transporte",
                    key="historico_form_status"
                )
                
            # Observações (largura total)
            observacao = st.text_area(
                "Observações",
                value=default_observacao,
                placeholder="Observações adicionais sobre o transporte",
                help="Informações complementares",
                key="historico_form_observacao"
            )
            
            # ID da solicitação original
            if solicitacao:
                id_solicitacao_origem = solicitacao.id_solicitacao
                st.info(f"📋 ID da Solicitação Original: {id_solicitacao_origem}")
            else:
                id_solicitacao_origem = st.number_input(
                    "ID da Solicitação Original (opcional)",
                    min_value=0,
                    help="ID da solicitação que originou este histórico (deixe 0 se não houver)",
                    key="historico_form_id_origem"
                )
            
            # Botão de submit
            col_btn1, col_btn2, col_btn3 = st.columns([1, 2, 1])
            with col_btn2:
                if st.button("📝 Cadastrar Histórico", type="primary", use_container_width=True):
                    # Validações
                    errors = []
                    
                    if not setor or len(setor.strip()) < 2:
                        errors.append("Setor é obrigatório e deve ter pelo menos 2 caracteres.")
                    
                    if not destino or len(destino.strip()) < 3:
                        errors.append("Destino é obrigatório e deve ter pelo menos 3 caracteres.")
                    
                    if not veiculo or len(veiculo.strip()) < 2:
                        errors.append("Veículo é obrigatório e deve ter pelo menos 2 caracteres.")
                    
                    if not placa or len(placa.strip()) < 7:
                        errors.append("Placa é obrigatória e deve ter pelo menos 7 caracteres.")
                    
                    if not motorista or len(motorista.strip()) < 3:
                        errors.append("Motorista é obrigatório e deve ter pelo menos 3 caracteres.")
                    
                    if hora_retorno and hora_retorno <= hora_saida:
                        errors.append("Hora de retorno deve ser posterior à hora de saída.")
                        
                    if errors:
                        for error in errors:
                            st.error(f"❌ {error}")
                    else:
                        try:
                            # Criar registro de histórico
                            historico = HistoricoTransp(
                                id_solicitacao_origem=id_solicitacao_origem if id_solicitacao_origem > 0 else 0,
                                data=data,
                                hora_saida=hora_saida,
                                hora_retorno=hora_retorno if hora_retorno else None,
                                setor=setor.strip(),
                                destino=destino.strip(),
                                prioridade=prioridade,
                                tipo_transporte=tipo_transporte,
                                observacao=observacao.strip() if observacao else None,
                                veiculo=veiculo.strip(),
                                placa=placa.strip().upper(),
                                motorista=motorista.strip(),
                                status=status
                            )
                            
                            db_hist = SessionLocal()
                            db_hist.add(historico)
                            db_hist.commit()
                            db_hist.close()
                            
                            msg_placeholder = st.empty()
                            msg_placeholder.success("✅ Histórico cadastrado com sucesso!")
                            st.balloons()
                            time.sleep(3)
                            msg_placeholder.empty()
                            st.rerun()
                            
                        except Exception as e:
                            st.error(f"❌ Erro ao cadastrar histórico: {str(e)}")
    
    finally:
        db.close()


def show_historico_statistics():
    """Exibe estatísticas do histórico."""
    st.subheader("📊 Estatísticas do Histórico")
    
    db = SessionLocal()
    try:
        # Estatísticas gerais
        total_historicos = db.query(HistoricoTransp).count()
        historicos_concluidos = db.query(HistoricoTransp).filter(HistoricoTransp.status == "CONCLUÍDO").count()
        historicos_cancelados = db.query(HistoricoTransp).filter(HistoricoTransp.status == "CANCELADO").count()
        
        # Métricas principais
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total de Históricos", total_historicos)
        
        with col2:
            st.metric("Concluídos", historicos_concluidos)
        
        with col3:
            st.metric("Cancelados", historicos_cancelados)
        
        with col4:
            if total_historicos > 0:
                taxa_sucesso = (historicos_concluidos / total_historicos) * 100
                st.metric("Taxa de Sucesso", f"{taxa_sucesso:.1f}%")
            else:
                st.metric("Taxa de Sucesso", "0%")
        
        # Distribuição por status - Gráfico horizontal
        if total_historicos > 0:
            st.markdown("### 📈 Distribuição por Status")
            status_data = {
                "Concluídos": historicos_concluidos,
                "Cancelados": historicos_cancelados
            }
            
            # Criar gráfico horizontal com Plotly
            fig_status_hist = go.Figure(data=[
                go.Bar(
                    y=list(status_data.keys()),
                    x=list(status_data.values()),
                    orientation='h',
                    marker_color=['#28a745', '#dc3545'],
                    text=list(status_data.values()),
                    textposition='auto',
                )
            ])
            
            fig_status_hist.update_layout(
                title="Distribuição por Status",
                xaxis_title="Quantidade",
                yaxis_title="Status",
                height=250,
                showlegend=False,
                margin=dict(l=0, r=0, t=30, b=0)
            )
            
            st.plotly_chart(fig_status_hist, use_container_width=True)
        
        # Históricos por prioridade - Gráfico horizontal
        prioridade_stats = db.query(
            HistoricoTransp.prioridade,
            func.count(HistoricoTransp.id_hist)
        ).group_by(HistoricoTransp.prioridade).all()
        
        if prioridade_stats:
            st.markdown("### 🚨 Distribuição por Prioridade")
            prioridade_data = {prioridade: count for prioridade, count in prioridade_stats}
            
            # Criar gráfico horizontal com Plotly
            fig_prioridade_hist = go.Figure(data=[
                go.Bar(
                    y=list(prioridade_data.keys()),
                    x=list(prioridade_data.values()),
                    orientation='h',
                    marker_color=['#dc3545', '#fd7e14', '#ffc107', '#28a745'],
                    text=list(prioridade_data.values()),
                    textposition='auto',
                )
            ])
            
            fig_prioridade_hist.update_layout(
                title="Distribuição por Prioridade",
                xaxis_title="Quantidade",
                yaxis_title="Prioridade",
                height=250,
                showlegend=False,
                margin=dict(l=0, r=0, t=30, b=0)
            )
            
            st.plotly_chart(fig_prioridade_hist, use_container_width=True)
        
        # Históricos por tipo - Gráfico horizontal
        tipo_stats = db.query(
            HistoricoTransp.tipo_transporte,
            func.count(HistoricoTransp.id_hist)
        ).group_by(HistoricoTransp.tipo_transporte).all()
        
        if tipo_stats:
            st.markdown("### 🚗 Tipos de Transporte")
            tipo_data = {tipo: count for tipo, count in tipo_stats}
            
            # Criar gráfico horizontal com Plotly
            fig_tipo = go.Figure(data=[
                go.Bar(
                    y=list(tipo_data.keys()),
                    x=list(tipo_data.values()),
                    orientation='h',
                    marker_color='#007bff',
                    text=list(tipo_data.values()),
                    textposition='auto',
                )
            ])
            
            fig_tipo.update_layout(
                title="Tipos de Transporte",
                xaxis_title="Quantidade",
                yaxis_title="Tipo",
                height=250,
                showlegend=False,
                margin=dict(l=0, r=0, t=30, b=0)
            )
            
            st.plotly_chart(fig_tipo, use_container_width=True)
        
        # Históricos por motorista - Gráfico horizontal
        motorista_stats = db.query(
            HistoricoTransp.motorista,
            func.count(HistoricoTransp.id_hist)
        ).group_by(HistoricoTransp.motorista).order_by(func.count(HistoricoTransp.id_hist).desc()).limit(10).all()
        
        if motorista_stats:
            st.markdown("### 👨‍💼 Top 10 Motoristas")
            motorista_data = {motorista: count for motorista, count in motorista_stats}
            
            # Criar gráfico horizontal com Plotly
            fig_motorista = go.Figure(data=[
                go.Bar(
                    y=list(motorista_data.keys()),
                    x=list(motorista_data.values()),
                    orientation='h',
                    marker_color='#6f42c1',
                    text=list(motorista_data.values()),
                    textposition='auto',
                )
            ])
            
            fig_motorista.update_layout(
                title="Top 10 Motoristas",
                xaxis_title="Quantidade",
                yaxis_title="Motorista",
                height=400,
                showlegend=False,
                margin=dict(l=0, r=0, t=30, b=0)
            )
            
            st.plotly_chart(fig_motorista, use_container_width=True)
    
    finally:
        db.close()


if __name__ == "__main__":
    show_admin_dashboard()
