# 🚑 Sistema de Transporte Hospitalar

## 📋 Visão Geral

Sistema completo de gestão de solicitações de transporte hospitalar desenvolvido com **Streamlit** e **PostgreSQL**. Permite que usuários solicitem transportes e administradores gerenciem recursos, solicitações e relatórios de forma eficiente.

## ✨ Funcionalidades

### 👤 Para Usuários Comuns
- **Dashboard Interativo** com métricas personalizadas
- **Formulário Completo** de nova solicitação com validações
- **Sistema de Filtros Avançados** para visualizar solicitações
- **Visualização Detalhada** de cada solicitação
- **Perfil do Usuário** com estatísticas pessoais
- **Geração de PDF** profissional para solicitações
- **Sistema de Notificações** inteligentes

### 👨‍💼 Para Administradores
- **Dashboard Administrativo** com métricas avançadas
- **Gestão Completa** de solicitações (aprovação, recusa, alocação)
- **Sistema de Relatórios** abrangente (5 tipos de relatórios)
- **Logs de Auditoria** e segurança
- **Gestão de Recursos** (usuários, veículos, motoristas)
- **Conclusão de Serviço** com histórico permanente
- **Sistema de Otimização** de performance

## 🏗️ Arquitetura

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Frontend      │    │   Backend       │    │   Database      │
│   Streamlit     │◄──►│   Python        │◄──►│   PostgreSQL    │
│   (Port 8501)   │    │   SQLAlchemy    │    │   (Port 5432)   │
└─────────────────┘    └─────────────────┘    └─────────────────┘
```

## 📦 Estrutura do Projeto

```
trans_app/
├── app/                    # Módulo principal
│   ├── __init__.py
│   └── models.py          # Modelos SQLAlchemy
├── pages/                 # Páginas do Streamlit
│   ├── dashboard_admin.py # Dashboard administrativo
│   ├── dashboard_user.py  # Dashboard do usuário
│   └── login.py          # Página de login
├── app.py                 # Aplicação principal
├── auth.py               # Sistema de autenticação
├── db.py                 # Configuração do banco
├── reports.py            # Sistema de relatórios
├── audit.py              # Logs de auditoria
├── pdf_generator.py      # Geração de PDF
├── shared_views.py       # Visualizações compartilhadas
├── user_profile.py       # Perfil do usuário
├── service_completion.py # Conclusão de serviços
├── notifications.py      # Sistema de notificações
├── performance_optimizer.py # Otimização de performance
├── test_simple.py        # Testes básicos
├── requirements.txt      # Dependências
├── DEPLOY.md            # Guia de deploy
└── README.md            # Este arquivo
```

## 🚀 Instalação e Configuração

### Pré-requisitos
- **Python 3.8+**
- **PostgreSQL 12+**
- **Git**

### 1. Clone o Repositório
```bash
git clone https://github.com/seu-usuario/transp_system.git
cd transp_system
```

### 2. Instale as Dependências
```bash
pip install -r requirements.txt
```

### 3. Configure o Banco de Dados
```bash
# Crie o banco de dados PostgreSQL
createdb transp_db

# Configure as variáveis de ambiente
export DATABASE_URL="postgresql://usuario:senha@localhost:5432/transp_db"
```

### 4. Inicialize o Sistema
```bash
# Crie as tabelas
python -c "from db import create_tables; create_tables()"

# Crie o usuário admin padrão
python -c "from auth import create_default_admin; create_default_admin()"
```

### 5. Execute a Aplicação
```bash
streamlit run app.py
```

## 🔧 Configuração

### Variáveis de Ambiente
```env
DATABASE_URL=postgresql://usuario:senha@localhost:5432/transp_db
SECRET_KEY=sua_chave_secreta_muito_segura
DEBUG=False
HOST=0.0.0.0
PORT=8501
```

### Configuração do Streamlit
```toml
# .streamlit/config.toml
[theme]
primaryColor = "#8DC848"
secondaryBackgroundColor = "#145D50"
```

## 📊 Funcionalidades Detalhadas

### 🔐 Sistema de Autenticação
- Hash SHA-256 com salt para senhas
- Gestão de sessão com Streamlit
- Perfis de usuário (admin/user)
- Criação automática de admin padrão

### 📋 Gestão de Solicitações
- **Criação:** Formulário completo com validações
- **Aprovação/Recusa:** Interface administrativa
- **Alocação:** Veículos e motoristas
- **Conclusão:** Histórico permanente
- **PDF:** Geração profissional

### 📈 Relatórios e Estatísticas
- **Visão Geral:** Métricas do sistema
- **Transportes:** Tipos e prioridades
- **Usuários:** Atividade e estatísticas
- **Locais:** Destinos e origens
- **Detalhado:** Exportação CSV

### 🔍 Sistema de Auditoria
- **Logs de Alterações:** Rastreabilidade completa
- **Atividade do Sistema:** Métricas em tempo real
- **Segurança:** Tentativas de login
- **Performance:** Análise de queries

## 🧪 Testes

### Executar Testes
```bash
python test_simple.py
```

### Resultados Esperados
```
Iniciando testes basicos...
PASSOU - Conexao com Banco
PASSOU - Sistema de Autenticacao
PASSOU - Criacao de Usuario
PASSOU - Criacao de Solicitacao
PASSOU - Performance de Consulta

Resultados dos Testes:
Passou: 5
Falhou: 0
Taxa de Sucesso: 100.0%
```

## 🚀 Deploy

### Deploy Local
```bash
streamlit run app.py --server.headless true --server.port 8501
```

### Deploy com Systemd
```bash
# Crie o serviço
sudo nano /etc/systemd/system/transp-system.service

# Ative o serviço
sudo systemctl enable transp-system
sudo systemctl start transp-system
```

### Deploy com Docker
```bash
docker build -t transp-system .
docker run -d -p 8501:8501 transp-system
```

Para instruções detalhadas de deploy, consulte [DEPLOY.md](DEPLOY.md).

## 📊 Banco de Dados

### Schema Principal: `transp`

#### Tabelas Principais
- **`setores`** - Setores do hospital
- **`locais`** - Locais de origem e destino
- **`usuarios_transp`** - Usuários do sistema
- **`veiculos`** - Frota de veículos
- **`motoristas`** - Motoristas disponíveis
- **`solicitacoes`** - Solicitações de transporte
- **`hist_transp`** - Histórico de serviços
- **`status_log`** - Logs de auditoria

#### Relacionamentos
- Usuários → Solicitações (1:N)
- Setores → Solicitações (1:N)
- Locais → Solicitações (1:N)
- Veículos → Solicitações (1:N)
- Motoristas → Solicitações (1:N)

## 🔒 Segurança

### Autenticação
- Hash SHA-256 com salt
- Sessões seguras
- Controle de acesso por perfil

### Banco de Dados
- Conexões criptografadas
- Índices otimizados
- Logs de auditoria

### Aplicação
- Validação de entrada
- Sanitização de dados
- Controle de sessão

## 📈 Performance

### Otimizações Implementadas
- **Índices:** Consultas otimizadas
- **Pool de Conexões:** Configurações otimizadas
- ****Cache:** Configurações de memória
- **Limpeza:** Remoção automática de dados antigos

### Monitoramento
- Métricas de sistema
- Análise de queries
- Alertas de performance

## 🛠️ Desenvolvimento

### Estrutura de Código
- **Modular:** Separação clara de responsabilidades
- **Documentado:** Docstrings em todas as funções
- **Testado:** Testes de integração
- **Otimizado:** Performance monitorada

### Padrões Utilizados
- **MVC:** Separação de modelos, views e controllers
- **Repository:** Padrão para acesso a dados
- **Factory:** Criação de objetos
- **Observer:** Sistema de notificações

## 📞 Suporte

### Contatos
- **Email:** suporte@transp-system.com
- **Telefone:** (85) 99999-9999
- **Documentação:** https://docs.transp-system.com

### Recursos Adicionais
- **GitHub:** https://github.com/seu-usuario/transp_system
- **Wiki:** https://github.com/seu-usuario/transp_system/wiki
- **Issues:** https://github.com/seu-usuario/transp_system/issues

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 🤝 Contribuição

1. Fork o projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Changelog

### v1.0.0 (2024-10-03)
- ✅ Sistema completo de transporte hospitalar
- ✅ Dashboard para usuários e administradores
- ✅ Sistema de relatórios avançado
- ✅ Geração de PDF profissional
- ✅ Sistema de auditoria completo
- ✅ Testes de integração
- ✅ Documentação completa

## 🎯 Roadmap

### Próximas Versões
- [ ] **v1.1.0** - Notificações por email
- [ ] **v1.2.0** - API REST
- [ ] **v1.3.0** - App mobile
- [ ] **v2.0.0** - Microserviços

---

## 🏆 Conclusão

O **Sistema de Transporte Hospitalar** é uma solução completa e profissional para gestão de solicitações de transporte em hospitais. Desenvolvido com as melhores práticas de desenvolvimento, oferece uma experiência robusta e escalável para usuários e administradores.

**🚀 Pronto para produção!**

---

**Desenvolvido com ❤️ para a saúde pública**
