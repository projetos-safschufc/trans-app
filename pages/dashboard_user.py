"""
Dashboard do usuário comum.
"""
import streamlit as st
from datetime import datetime, date
from sqlalchemy.orm import Session
from db import SessionLocal
from app.models import Solicitacao, Local, Setor, Veiculo
from auth import get_current_user, logout_user
# Módulos removidos - funcionalidades básicas apenas


def show_user_dashboard():
    """Exibe o dashboard do usuário."""
    user = get_current_user()
    if not user:
        st.error("❌ Usuário não encontrado.")
        return
    
    # Cabeçalho simples
    st.title(f"👋 Bem-vindo, {user['nome']}")
    st.markdown("Dashboard do Usuário - Sistema de Transporte Hospitalar")
    
    # Sidebar com informações do usuário
    with st.sidebar:
        st.markdown("### 👤 Perfil do Usuário")
        st.markdown(f"**Nome:** {user['nome']}")
        st.markdown(f"**Email:** {user['email']}")
        st.markdown(f"**Perfil:** {user['perfil'].title()}")
        
        st.divider()
        
        if st.button("🚪 Sair"):
            logout_user()
            st.rerun()
    
    # Tabs principais
    tab1, tab2, tab3 = st.tabs([
        "📊 Dashboard", "📝 Nova Solicitação", "📋 Minhas Solicitações"
        #"⚡ Ações Rápidas", "👤 Meu Perfil", "📄 PDF"
    ])
    
    with tab1:
        show_dashboard_overview(user['id'])
    
    with tab2:
        show_new_request_form(user['id'])
    
    with tab3:
        show_user_requests(user['id'])
    
    

def show_dashboard_overview(user_id: int):
    """Exibe visão geral do dashboard."""
    db = SessionLocal()
    try:
        # Estatísticas básicas
        total_solicitacoes = db.query(Solicitacao).filter(Solicitacao.id_usuario == user_id).count()
        solicitacoes_pendentes = db.query(Solicitacao).filter(
            Solicitacao.id_usuario == user_id,
            Solicitacao.status == "aguardando"
        ).count()
        solicitacoes_aprovadas = db.query(Solicitacao).filter(
            Solicitacao.id_usuario == user_id,
            Solicitacao.status == "em andamento"
        ).count()
        solicitacoes_concluidas = db.query(Solicitacao).filter(
            Solicitacao.id_usuario == user_id,
            Solicitacao.status == "concluído"
        ).count()
        solicitacoes_recusadas = db.query(Solicitacao).filter(
            Solicitacao.id_usuario == user_id,
            Solicitacao.status == "recusado"
        ).count()
        
        # Métricas principais
        col1, col2, col3, col4, col5 = st.columns(5)
        with col1:
            st.metric("Total", total_solicitacoes, delta=None)
        with col2:
            st.metric("🟡 Pendentes", solicitacoes_pendentes, delta=None)
        with col3:
            st.metric("🔵 Em Andamento", solicitacoes_aprovadas, delta=None)
        with col4:
            st.metric("🟢 Concluídas", solicitacoes_concluidas, delta=None)
        with col5:
            st.metric("🔴 Recusadas", solicitacoes_recusadas, delta=None)
        
        # Alertas e notificações
        if solicitacoes_pendentes > 0:
            st.warning(f"Você tem {solicitacoes_pendentes} solicitação(ões) aguardando aprovação.")
        
        if solicitacoes_aprovadas > 0:
            st.info(f"Você tem {solicitacoes_aprovadas} solicitação(ões) em andamento.")
        
        # Gráfico de status (se houver dados)
        if total_solicitacoes > 0:
            st.subheader("Distribuição por Status")
            status_data = {
                "Pendentes": solicitacoes_pendentes,
                "Em Andamento": solicitacoes_aprovadas,
                "Concluídas": solicitacoes_concluidas,
                "Recusadas": solicitacoes_recusadas
            }
            st.bar_chart(status_data)
        
        # Solicitações recentes
        st.subheader("📋 Solicitações Recentes")
        recent_requests = db.query(Solicitacao).filter(
            Solicitacao.id_usuario == user_id
        ).order_by(Solicitacao.criado_em.desc()).limit(5).all()
        
        if recent_requests:
            for req in recent_requests:
                with st.container():
                    col1, col2, col3 = st.columns([3, 1, 1])
                    with col1:
                        st.write(f"**{req.passageiro}** - {req.tipo_transporte}")
                        st.write(f"📅 {req.data_embarque} às {req.hora_embarque}")
                        if req.descricao:
                            st.write(f"📝 {req.descricao[:50]}{'...' if len(req.descricao) > 50 else ''}")
                    with col2:
                        status_config = {
                            "aguardando": ("🟡", "Aguardando Aprovação"),
                            "em andamento": ("🔵", "Em Andamento"), 
                            "concluído": ("🟢", "Concluído"),
                            "recusado": ("🔴", "Recusado")
                        }
                        icon, text = status_config.get(req.status, ("⚪", req.status.title()))
                        st.write(f"{icon} {text}")
                    with col3:
                        if req.prioridade:
                            priority_colors = {
                                "BAIXA": "🟢",
                                "MÉDIA": "🟡", 
                                "ALTA": "🟠",
                                "URGENTE": "🔴"
                            }
                            icon = priority_colors.get(req.prioridade, "⚪")
                            st.write(f"{icon} {req.prioridade}")
                        st.write(f"#{req.id_solicitacao}")
                    st.divider()
        else:
            st.info("Nenhuma solicitação encontrada. Crie sua primeira solicitação na aba 'Nova Solicitação'.")
            
    finally:
        db.close()


def show_new_request_form(user_id: int):
    """Exibe formulário de nova solicitação."""
    st.subheader("📝 Nova Solicitação de Transporte")
    st.info("Preencha todos os campos obrigatórios (*) para criar sua solicitação de transporte.")
    
    db = SessionLocal()
    try:
        # Busca dados para os selects
        locais = db.query(Local).filter(Local.ativo == True).all()
        setores = db.query(Setor).filter(Setor.ativo == True).all()
        veiculos = db.query(Veiculo).filter(Veiculo.ativo == True).all()
        
        if not locais:
            st.error("Nenhum local cadastrado. Entre em contato com o administrador.")
            return
        
        if not setores:
            st.error("Nenhum setor cadastrado. Entre em contato com o administrador.")
            return
        
        if not veiculos:
            st.error("Nenhum veículo ativo disponível. Entre em contato com o administrador.")
            return
        
        with st.form("nova_solicitacao", clear_on_submit=True):
            # Seção 1: Dados do Paciente
            #st.markdown("### 👤 Dados do Paciente")

            col0, col1, col2, col3, col4,col5 = st.columns(6)

            with col0:
                setor = st.selectbox(
                    "Setor Solicitante",
                    options=[(s.id, s.setor_controle) for s in setores],
                    format_func=lambda x: x[1] if x else "Selecione...",
                    help="Setor que está solicitando o transporte",
                    width=300
                )
            with col1:
                passageiro = st.text_input(
                    "Nome do Paciente/Passageiro *", 
                    placeholder="Nome completo",
                    help="Nome completo do paciente que necessita do transporte"
                )  
            with col2:
                veiculo = st.selectbox(
                    "Veículo *", 
                    options=[(None, "Selecione um veículo...")] + [(v.id_veiculo, f"{v.tipo_veiculo} - máximo de {v.capacidade_passageiros} pessoas") for v in veiculos],
                    format_func=lambda x: x[1] if x else "Selecione um veículo...",
                    help="Veículo ativo disponível para o transporte",
                    key="veiculo"
                )

         

            # --- Coluna da quantidade ---
            with col3:
                # Obter capacidade máxima baseada no veículo selecionado
                selected_vehicle = None
                max_capacity = 10  # Valor padrão
                
                if veiculo:
                    # Buscar o veículo selecionado para obter sua capacidade
                    selected_vehicle = next((v for v in veiculos if v.id_veiculo == veiculo[0]), None)
                    if selected_vehicle:
                        max_capacity = selected_vehicle.capacidade_passageiros
                
                # Garantir que a quantidade de pessoas não exceda a capacidade máxima
                if 'qtd_pessoas' in st.session_state and st.session_state.qtd_pessoas > max_capacity:
                    st.session_state.qtd_pessoas = max_capacity
                
                # Verificar se o veículo mudou e forçar re-render se necessário
                current_vehicle_id = veiculo[0] if veiculo else None
                if 'last_selected_vehicle' not in st.session_state:
                    st.session_state.last_selected_vehicle = None
                
                # Se o veículo mudou, resetar a quantidade de pessoas
                if st.session_state.last_selected_vehicle != current_vehicle_id:
                    st.session_state.last_selected_vehicle = current_vehicle_id
                    if 'qtd_pessoas' in st.session_state:
                        del st.session_state.qtd_pessoas
                
                # Usar uma chave única baseada no veículo para forçar re-render
                vehicle_key = f"qtd_pessoas_{current_vehicle_id if current_vehicle_id else 'none'}"
                
                ## este campo deve ser limitado pela capacidade do veículo selecionado
                qtd_pessoas = st.number_input(
                    "Quantidade de Pessoas *",           
                    min_value=1,
                    max_value=max_capacity,
                    value=min(st.session_state.get('qtd_pessoas', 1), max_capacity),
                    key=vehicle_key,
                    help=f"Incluindo acompanhantes (máximo: {max_capacity} pessoas)"
                )
                
                # Mostrar informação da capacidade do veículo selecionado
                if veiculo and selected_vehicle:
                    st.caption(f"🚗 Capacidade do veículo: {max_capacity} pessoas")
                elif not veiculo:
                    st.caption("⚠️ Selecione um veículo para ver a capacidade")           
            with col4:
                local_partida = st.selectbox(
                    "Local de Partida",
                    options=[(None, "Não especificado")] + [(l.id_local, f"{l.hospital} - {l.nome}") for l in locais],
                    format_func=lambda x: x[1] if x else "Selecione...",
                    help="Local de onde o paciente será retirado"
                )
            with col5:
                local_destino = st.text_input(
                    "Local de Destino *",
                    placeholder="Digite o local de destino (ex: Hospital X, Clínica Y, Endereço específico)",
                    help="Local para onde o paciente será levado - pode ser qualquer local do município ou outro município"
                )
                #necessidades_especiais = st.checkbox("Necessidades Especiais", help="Marque se o paciente tem necessidades especiais")               
            
            # Seção 2: Detalhes da Viagem
           # st.markdown("### 🚗 Detalhes da Viagem")
            col0, col1, col2, col3, col4,col5 = st.columns(6)

            with col0:
                 tipo_transporte = st.selectbox(
                    "Tipo de Serviço *",
                    ["Ambulatório", "Internação", "Consulta", "Exame", "Emergência", "Transferência","Outros"],
                    help="Tipo de transporte necessário"
                )
            
            with col1:               
                prioridade = st.selectbox(
                    "Prioridade *",
                    ["BAIXA", "MÉDIA", "ALTA", "URGENTE"],
                    index=1,
                    help="Nível de urgência da solicitação"
                )
            
            with col2:
                data_embarque = st.date_input(
                    "Data do Embarque *", 
                    min_value=date.today(),
                    value=date.today(),
                    format="DD/MM/YYYY"
                )
            with col3:
                hora_embarque = st.time_input(
                    "Horário do Embarque *",
                    help="Horário desejado para o embarque"
                )
            with col4:
                hora_retorno = st.time_input(
                    "Horário de Retorno (opcional)",
                    help="Horário previsto para retorno (se aplicável)"
                )
            with col5:
                telefone = st.text_input(
                    "Telefone de Contato", 
                    placeholder="(XX) XXXXX-XXXX",
                    help="Telefone para contato em caso de necessidade"
                )
                        
            
            # Seção 3: Informações Adicionais
            #st.markdown("### 📋 Informações Adicionais")
            
            # Descrição detalhada
            descricao = st.text_area(
                "Descrição/Observações", 
                placeholder="Detalhes sobre a necessidade de transporte, condições do paciente, equipamentos necessários, etc...",
                help="Informações importantes sobre o transporte solicitado",
                height=40
            )
            
            # Observações médicas
            observacoes_medicas = st.text_area(
                "Observações Médicas (opcional)",
                placeholder="Condições médicas, medicamentos, restrições, etc...",
                help="Informações médicas relevantes para o transporte",
                height=40
            )
            
            # Acompanhante
            #tem_acompanhante = st.checkbox("Paciente terá acompanhante")
            #if tem_acompanhante:
            #    nome_acompanhante = st.text_input("Nome do Acompanhante", placeholder="Nome do acompanhante")
            #else:
            #    nome_acompanhante = None
            
            # Seção de Horários Disponíveis (dentro do formulário)
            st.markdown("---")
            
            # Botão para atualizar horários disponíveis
            col1, col2, col3 = st.columns([1, 1, 1])
            with col1:
                st.markdown("### 🕐 HORÁRIOS VAGOS PARA A DATA")
            with col2:
                st.write("")
            with col3:
                if st.form_submit_button("🔄 Atualizar Horários Disponíveis", type="secondary", use_container_width=True):
                    # Forçar atualização dos horários
                    if data_embarque:
                        # Atualizar session state com a data atual do formulário
                        st.session_state.selected_date = data_embarque
                        if hora_embarque:
                            st.session_state.selected_time = hora_embarque
                        st.rerun()
                    else:
                        st.warning("⚠️ Selecione uma data de embarque primeiro.")

           
            
            # Exibir horários disponíveis se uma data foi selecionada
            if data_embarque:
                # Atualizar session state com a data e horário selecionados
                st.session_state.selected_date = data_embarque
                if hora_embarque:
                    st.session_state.selected_time = hora_embarque
                # Sempre usar a data do formulário para garantir sincronização
                show_available_times(data_embarque, hora_embarque)
            else:
                st.info("📅 **Selecione uma data de embarque** para visualizar os horários disponíveis.")
                st.caption("💡 Os horários são atualizados automaticamente quando você seleciona uma data.")
            
            # Botão de envio
            col1, col2, col3 = st.columns([1, 2, 1])
            with col1:
                submitted = st.form_submit_button("📤 Enviar Solicitação", type="primary", use_container_width=True)
            with col2:
                st.write(" ")
            with col3:
                st.write(" ")
            
            if submitted:
                # Validações de negócio
                errors = []
                
                # Campos obrigatórios
                if not passageiro or len(passageiro.strip()) < 3:
                    errors.append("Nome do paciente deve ter pelo menos 3 caracteres.")
                
                if not local_destino or len(local_destino.strip()) < 3:
                    errors.append("Local de destino é obrigatório e deve ter pelo menos 3 caracteres.")
                
                if not tipo_transporte:
                    errors.append("Tipo de transporte é obrigatório.")
                
                if not setor:
                    errors.append("Setor solicitante é obrigatório.")
                
                # Validações de lógica de negócio
                # Nota: Destino agora é texto livre, não há validação de diferença
                
                # Validação de capacidade do veículo
                if veiculo:
                    selected_vehicle = next((v for v in veiculos if v.id_veiculo == veiculo[0]), None)
                    if selected_vehicle and qtd_pessoas > selected_vehicle.capacidade_passageiros:
                        errors.append(f"Quantidade de pessoas ({qtd_pessoas}) excede a capacidade do veículo selecionado ({selected_vehicle.capacidade_passageiros} pessoas).")
                
                # Validação de data
                if data_embarque < date.today():
                    errors.append("Data do embarque não pode ser no passado.")
                
                # Validação de horário de retorno
                if hora_retorno and hora_retorno <= hora_embarque:
                    errors.append("Horário de retorno deve ser posterior ao horário de embarque.")
                
                # Validação de prioridade para urgência
                if prioridade == "URGENTE" and data_embarque > date.today():
                    errors.append("Solicitações urgentes devem ser para hoje.")
                
                if errors:
                    for error in errors:
                        st.error(error)
                else:
                    try:
                        # Cria solicitação
                        solicitacao = Solicitacao(
                            id_setor=setor[0],
                            tipo_transporte=tipo_transporte,
                            passageiro=passageiro.strip(),
                            telefone=telefone.strip() if telefone else None,
                            qtd_pessoas=qtd_pessoas,
                            id_veiculo=veiculo[0] if veiculo else None,
                            id_local_partida=local_partida[0] if local_partida and local_partida[0] else None,
                            id_local_destino=None,  # Destino agora é texto livre
                            nome_local_destino_livre=local_destino.strip() if local_destino else None,
                            data_embarque=data_embarque,
                            hora_embarque=hora_embarque,
                            hora_retorno=hora_retorno,
                            descricao=descricao.strip() if descricao else None,
                            prioridade=prioridade,
                            id_usuario=user_id,
                            status="aguardando"
                        )
                        
                        db.add(solicitacao)
                        db.commit()
                        
                        # Mensagem de sucesso personalizada
                        st.success(f"✅ Solicitação #{solicitacao.id_solicitacao} enviada com sucesso!")
                        st.info(f"📋 **Resumo da Solicitação:**")
                        st.write(f"• **Passageiro:** {passageiro}")
                        st.write(f"• **Tipo:** {tipo_transporte}")
                        st.write(f"• **Data/Hora:** {data_embarque} às {hora_embarque}")
                        st.write(f"• **Prioridade:** {prioridade}")
                        st.write(f"• **Status:** Aguardando aprovação")
                        
                        if prioridade in ["ALTA", "URGENTE"]:
                            st.warning("⚠️ Solicitação de alta prioridade - será processada com urgência.")
                        
                        st.rerun()
                        
                    except Exception as e:
                        st.error(f"Erro ao criar solicitação: {e}")
                        db.rollback()
    
    finally:
        db.close()


def get_available_times(selected_date, db, selected_time=None):
    """Calcula horários disponíveis para uma data específica em intervalos de 30 minutos, considerando o horário de embarque selecionado."""
    try:
        from datetime import datetime, date, time
        
        # Horários de trabalho: 0h às 23h30 (intervalos de 30 minutos)
        start_hour = 0
        end_hour = 23
        
        # Obter hora atual
        current_time = datetime.now()
        current_hour = current_time.hour
        current_minute = current_time.minute
        
        # Se a data selecionada é hoje, considerar apenas horários >= hora atual
        # Se um horário foi selecionado pelo usuário, usar esse horário como referência
        if selected_date == date.today():
            if selected_time:
                # Usar o horário selecionado pelo usuário como referência
                user_hour = selected_time.hour
                user_minute = selected_time.minute
                
                # Verificar se o horário selecionado é válido para hoje
                if user_hour < current_hour or (user_hour == current_hour and user_minute <= current_minute):
                    # Se o horário selecionado já passou, usar a hora atual
                    reference_hour = current_hour
                    reference_minute = current_minute
                else:
                    # Usar o horário selecionado pelo usuário
                    reference_hour = user_hour
                    reference_minute = user_minute
            else:
                # Usar a hora atual se nenhum horário foi selecionado
                reference_hour = current_hour
                reference_minute = current_minute
            
            # Verificar se ainda há horários disponíveis hoje
            if reference_hour >= 23 and reference_minute >= 30:
                # Se já passou das 23:30, não há mais horários disponíveis hoje
                return []
            
            # Se estamos no primeiro semestre da hora, considerar a partir da hora de referência
            if reference_minute < 30:
                start_hour = reference_hour
                start_minute = 30 if reference_minute > 0 else 0
            else:
                # Se estamos no segundo semestre, considerar a partir da próxima hora
                next_hour = reference_hour + 1
                if next_hour > 23:
                    # Se já passou das 23h, não há mais horários disponíveis hoje
                    return []
                start_hour = next_hour
                start_minute = 0
        
        # Buscar solicitações já agendadas para a data
        existing_requests = db.query(Solicitacao).filter(
            Solicitacao.data_embarque == selected_date,
            Solicitacao.status.in_(["aguardando", "em andamento"])
        ).all()
        
        # Criar lista de horários ocupados (considerando intervalos de 30 minutos)
        occupied_times = []
        for request in existing_requests:
            if request.hora_embarque:
                try:
                    # Validar se o horário é válido antes de converter
                    if hasattr(request.hora_embarque, 'hour') and hasattr(request.hora_embarque, 'minute'):
                        # Verificar se os valores estão dentro dos limites válidos
                        if (0 <= request.hora_embarque.hour <= 23 and 
                            0 <= request.hora_embarque.minute <= 59):
                            # Converter para string no formato HH:MM
                            time_str = request.hora_embarque.strftime("%H:%M")
                            occupied_times.append(time_str)
                        else:
                            # Log do horário inválido (sem quebrar a aplicação)
                            st.warning(f"⚠️ Horário inválido encontrado no banco: {request.hora_embarque}")
                    else:
                        # Tentar converter diretamente se for string
                        if isinstance(request.hora_embarque, str):
                            # Validar formato HH:MM
                            import re
                            if re.match(r'^\d{2}:\d{2}$', request.hora_embarque):
                                occupied_times.append(request.hora_embarque)
                except (ValueError, AttributeError) as e:
                    # Ignorar horários inválidos e continuar
                    st.warning(f"⚠️ Erro ao processar horário: {request.hora_embarque} - {str(e)}")
                    continue
        
        # Gerar lista de horários disponíveis em intervalos de 30 minutos
        available_times = []
        
        # Se é hoje, começar do horário de referência ajustado
        if selected_date == date.today():
            # Calcular o próximo intervalo de 30 minutos baseado no horário de referência
            if reference_minute < 30:
                # Primeiro semestre: próximo horário é :30 da hora de referência
                start_time = time(reference_hour, 30)
            else:
                # Segundo semestre: próximo horário é :00 da próxima hora
                next_hour = reference_hour + 1
                if next_hour > 23:
                    # Se já passou das 23h, não há mais horários disponíveis hoje
                    return []
                start_time = time(next_hour, 0)
        else:
            # Para datas futuras, começar do início do dia
            start_time = time(start_hour, 0)
        
        # Validar se o start_time é válido
        try:
            # Gerar todos os intervalos de 30 minutos
            current_time_obj = datetime.combine(selected_date, start_time)
            end_time_obj = datetime.combine(selected_date, time(end_hour, 30))
        except ValueError as e:
            st.error(f"❌ **Erro ao criar horários:** {e}")
            return []
        
        # Contador de segurança para evitar loops infinitos
        max_iterations = 48  # 24 horas * 2 intervalos por hora
        iteration_count = 0
        
        while current_time_obj <= end_time_obj and iteration_count < max_iterations:
            try:
                # Validar se o horário é válido
                if (0 <= current_time_obj.hour <= 23 and 
                    0 <= current_time_obj.minute <= 59):
                    
                    time_str = current_time_obj.strftime("%H:%M")
                    
                    # Verificar se o horário não está ocupado
                    if time_str not in occupied_times:
                        available_times.append(time_str)
                    
                    # Avançar 30 minutos usando timedelta para evitar problemas
                    from datetime import timedelta
                    current_time_obj = current_time_obj + timedelta(minutes=30)
                    iteration_count += 1
                    
                    # Verificar se não excedeu 23:59
                    if current_time_obj.hour > 23:
                        break
                        
                else:
                    break
            except (ValueError, OverflowError) as e:
                st.warning(f"⚠️ Erro ao processar horário: {current_time_obj} - {str(e)}")
                break
        
        return available_times
        
    except Exception as e:
        st.error(f"❌ **Erro ao calcular horários disponíveis:** {e}")
        st.info("💡 **Sugestões:**\n"
                "- Verifique se a data selecionada é válida\n"
                "- Tente atualizar os horários usando o botão 🔄\n"
                "- Entre em contato com a administração se o problema persistir")
        return []


def show_available_times(selected_date, selected_time=None):
    """Exibe horários disponíveis para a data selecionada, considerando o horário de embarque selecionado."""
    if not selected_date:
        return
    
    from datetime import datetime, date
    
    # Indicador de carregamento
    with st.spinner("🔄 Calculando horários disponíveis..."):
        db = SessionLocal()
        try:
            available_times = get_available_times(selected_date, db, selected_time)
            current_time = datetime.now()
            
            # Verificar se é um caso especial (muito tarde no dia)
            if selected_date == date.today() and current_time.hour >= 23 and current_time.minute >= 30:
                available_times = []  # Forçar lista vazia para horários muito tardios
        finally:
            db.close()
    
    # Cabeçalho da seção com status
    col1, col2, col3 = st.columns([1.5, 1, 1])
    with col1:
        # Informação sobre a data e horário selecionados
        if selected_date == date.today():
            if selected_time:
                st.info(f"📅 **Data selecionada:** {selected_date.strftime('%d/%m/%Y')} (Hoje) - Hora atual: {current_time.strftime('%H:%M')} - Horário de referência: {selected_time.strftime('%H:%M')}")
            else:
                st.info(f"📅 **Data selecionada:** {selected_date.strftime('%d/%m/%Y')} (Hoje) - Hora atual: {current_time.strftime('%H:%M')}")
        else:
            if selected_time:
                st.info(f"📅 **Data selecionada:** {selected_date.strftime('%d/%m/%Y')} - Horário de referência: {selected_time.strftime('%H:%M')}")
            else:
                st.info(f"📅 **Data selecionada:** {selected_date.strftime('%d/%m/%Y')}")
    with col2:
        # Indicador de status
        if available_times:
            st.success(f"✅ {len(available_times)} disponíveis")
        else:
            st.error("❌ Nenhum disponível")
    
    with col3:      
    
        # Indicador de sincronização
        if 'selected_date' in st.session_state and st.session_state.selected_date == selected_date:
            if selected_time and 'selected_time' in st.session_state and st.session_state.selected_time == selected_time:
                st.caption("🔄 **Sincronizado** com a data e horário do formulário")
            else:
                st.caption("🔄 **Sincronizado** com a data do formulário")
        else:
            st.caption("⚠️ **Não sincronizado** - Clique em 'Atualizar Horários' para sincronizar")
    
    if available_times:
        # Container para os horários disponíveis
        with st.container():
            st.markdown("**Horários Disponíveis:**")
            
            # Dividir horários em 8 colunas para melhor visualização
            num_columns = 8
            times_per_column = len(available_times) // num_columns
            if len(available_times) % num_columns != 0:
                times_per_column += 1
            
            cols = st.columns(num_columns)
            
            for i, col in enumerate(cols):
                with col:
                    start_idx = i * times_per_column
                    end_idx = min((i + 1) * times_per_column, len(available_times))
                    
                    for time_slot in available_times[start_idx:end_idx]:
                        # Usar markdown com fonte menor para melhor organização
                        st.markdown(
                            f'<div style="text-align: center; font-size: 0.8em; padding: 0.2em; margin: 0.1em; background-color: #e8f5e8; border-radius: 0.3em; border: 1px solid #4caf50;">'
                            f'<strong>{time_slot}</strong>'
                            f'</div>',
                            unsafe_allow_html=True
                        )
        
        # Informação adicional com timestamp
        current_timestamp = current_time.strftime('%H:%M:%S')
        if selected_date == date.today():
            if selected_time:
                st.success(f"✅ **{len(available_times)} horários disponíveis** para hoje (intervalos de 30 min, considerando horário de referência: {selected_time.strftime('%H:%M')})")
            else:
                st.success(f"✅ **{len(available_times)} horários disponíveis** para hoje (intervalos de 30 min, a partir de {current_time.strftime('%H:%M')})")
        else:
            if selected_time:
                st.success(f"✅ **{len(available_times)} horários disponíveis** para {selected_date.strftime('%d/%m/%Y')} (intervalos de 30 min, considerando horário de referência: {selected_time.strftime('%H:%M')})")
            else:
                st.success(f"✅ **{len(available_times)} horários disponíveis** para {selected_date.strftime('%d/%m/%Y')} (intervalos de 30 min)")
        
        # Timestamp da última atualização
        st.caption(f"🕐 Última atualização: {current_timestamp}")
        
    else:
        if selected_date == date.today():
            # Verificar se é muito tarde no dia
            if current_time.hour >= 23 and current_time.minute >= 30:
                st.warning("⚠️ **Nenhum horário disponível** para hoje. O horário de funcionamento (0h às 23h30) já terminou.")
                st.info("💡 Considere escolher uma data futura para sua solicitação.")
            else:
                st.warning("⚠️ **Nenhum horário disponível** para hoje. Todos os horários restantes (0h às 23h30) estão ocupados.")
                st.info("💡 Considere escolher outra data ou entre em contato com a administração.")
        else:
            st.warning("⚠️ **Nenhum horário disponível** para esta data. Todos os horários (0h às 23h30) estão ocupados.")
            st.info("💡 Considere escolher outra data ou entre em contato com a administração.")


def show_user_requests(user_id: int):
    """Exibe as solicitações do usuário."""
    st.subheader("📋 Minhas Solicitações")
    
    db = SessionLocal()
    try:
        # Filtros avançados
        st.markdown("### 🔍 Filtros")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            status_filter = st.selectbox(
                "Status",
                ["Todos", "aguardando", "em andamento", "concluído", "recusado"],
                help="Filtrar por status da solicitação"
            )
        
        with col2:
            prioridade_filter = st.selectbox(
                "Prioridade",
                ["Todas", "BAIXA", "MÉDIA", "ALTA", "URGENTE"],
                help="Filtrar por prioridade"
            )
        
        with col3:
            data_filter = st.date_input(
                "Data do Embarque",
                value=None,
                help="Filtrar por data específica"
            )
        
        with col4:
            tipo_filter = st.selectbox(
                "Tipo de Transporte",
                ["Todos", "Ambulatório", "Internação", "Consulta", "Exame", "Emergência", "Transferência"],
                help="Filtrar por tipo de transporte"
            )
        
        # Query com filtros
        query = db.query(Solicitacao).filter(Solicitacao.id_usuario == user_id)
        
        if status_filter != "Todos":
            query = query.filter(Solicitacao.status == status_filter)
        
        if prioridade_filter != "Todas":
            query = query.filter(Solicitacao.prioridade == prioridade_filter)
        
        if data_filter:
            query = query.filter(Solicitacao.data_embarque == data_filter)
        
        if tipo_filter != "Todos":
            query = query.filter(Solicitacao.tipo_transporte == tipo_filter)
        
        solicitacoes = query.order_by(Solicitacao.criado_em.desc()).all()
        
        # Estatísticas dos filtros
        if solicitacoes:
            st.info(f"📊 Encontradas {len(solicitacoes)} solicitação(ões) com os filtros aplicados.")
        else:
            st.warning("Nenhuma solicitação encontrada com os filtros aplicados.")
            return
        
        # Visualização das solicitações
        st.markdown("### 📝 Lista de Solicitações")
        
        for sol in solicitacoes:
            # Configuração visual baseada no status
            status_config = {
                "aguardando": ("🟡", "Aguardando Aprovação", "info"),
                "em andamento": ("🔵", "Em Andamento", "success"),
                "concluído": ("🟢", "Concluído", "success"),
                "recusado": ("🔴", "Recusado", "error")
            }
            
            icon, status_text, color = status_config.get(sol.status, ("⚪", sol.status.title(), "info"))
            
            # Container principal
            with st.container():
                # Header da solicitação
                col1, col2, col3, col4 = st.columns([3, 1, 1, 1])
                
                with col1:
                    st.write(f"**{icon} #{sol.id_solicitacao} - {sol.passageiro}**")
                    st.write(f"📅 {sol.data_embarque} às {sol.hora_embarque}")
                    st.write(f"🚗 {sol.tipo_transporte}")
                
                with col2:
                    st.write(f"**{status_text}**")
                    if sol.prioridade:
                        priority_colors = {
                            "BAIXA": "🟢",
                            "MÉDIA": "🟡", 
                            "ALTA": "🟠",
                            "URGENTE": "🔴"
                        }
                        icon = priority_colors.get(sol.prioridade, "⚪")
                        st.write(f"{icon} {sol.prioridade}")
                
                with col3:
                    st.write(f"👥 {sol.qtd_pessoas} pessoa(s)")
                    if sol.telefone:
                        st.write(f"📞 {sol.telefone}")
                
                with col4:
                    st.write(f"📅 Criado: {sol.criado_em.strftime('%d/%m/%Y')}")
                    if sol.veiculo:
                        st.write(f"🚗 Veículo: {sol.veiculo.nome}")
                
                # Expansor com detalhes
                with st.expander(f"Ver detalhes da solicitação #{sol.id_solicitacao}", expanded=False):
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.markdown("#### 📋 Informações Gerais")
                        st.write(f"**ID:** #{sol.id_solicitacao}")
                        st.write(f"**Passageiro:** {sol.passageiro}")
                        st.write(f"**Tipo:** {sol.tipo_transporte}")
                        st.write(f"**Prioridade:** {sol.prioridade}")
                        st.write(f"**Status:** {status_text}")
                        st.write(f"**Quantidade de Pessoas:** {sol.qtd_pessoas}")
                        
                        if sol.telefone:
                            st.write(f"**Telefone:** {sol.telefone}")
                        
                        if sol.descricao:
                            st.write(f"**Descrição:** {sol.descricao}")
                    
                    with col2:
                        st.markdown("#### 🚗 Detalhes do Transporte")
                        st.write(f"**Data/Hora:** {sol.data_embarque} às {sol.hora_embarque}")
                        
                        if sol.hora_retorno:
                            st.write(f"**Retorno:** {sol.hora_retorno}")
                        
                        if sol.local_partida:
                            st.write(f"**Partida:** {sol.local_partida.hospital} - {sol.local_partida.nome}")
                        else:
                            st.write("**Partida:** Não especificada")
                        
                        if sol.local_destino:
                            st.write(f"**Destino:** {sol.local_destino.hospital} - {sol.local_destino.nome}")
                        
                        if sol.veiculo:
                            st.write(f"**Veículo:** {sol.veiculo.nome} ({sol.veiculo.placa})")
                        
                        if sol.motorista:
                            st.write(f"**Motorista:** {sol.motorista.nome}")
                    
                    # Informações administrativas
                    if sol.observacoes_admin:
                        st.markdown("#### 👨‍💼 Observações Administrativas")
                        st.info(sol.observacoes_admin)
                    
                    # Histórico de alterações
                    st.markdown("#### 📊 Histórico")
                    st.write(f"**Criado em:** {sol.criado_em.strftime('%d/%m/%Y às %H:%M')}")
                    st.write(f"**Última atualização:** {sol.atualizado_em.strftime('%d/%m/%Y às %H:%M')}")
                    
                    # Ações disponíveis
                    if sol.status == "aguardando":
                        st.warning("⏳ Esta solicitação está aguardando aprovação administrativa.")
                    elif sol.status == "em andamento":
                        st.info("🚗 Esta solicitação está em andamento. O transporte foi aprovado e alocado.")
                    elif sol.status == "concluído":
                        st.success("✅ Esta solicitação foi concluída com sucesso.")
                    elif sol.status == "recusado":
                        st.error("❌ Esta solicitação foi recusada.")
                
                st.divider()
        
        # Resumo estatístico
        if len(solicitacoes) > 1:
            st.markdown("### 📊 Resumo Estatístico")
            col1, col2, col3, col4 = st.columns(4)
            
            status_counts = {}
            for sol in solicitacoes:
                status_counts[sol.status] = status_counts.get(sol.status, 0) + 1
            
            with col1:
                st.metric("Total", len(solicitacoes))
            with col2:
                st.metric("Pendentes", status_counts.get("aguardando", 0))
            with col3:
                st.metric("Em Andamento", status_counts.get("em andamento", 0))
            with col4:
                st.metric("Concluídas", status_counts.get("concluído", 0))
    
    finally:
        db.close()


if __name__ == "__main__":
    show_user_dashboard()
