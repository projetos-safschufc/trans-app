# 📘 Manual do Usuário Administrador
## Sistema de Transporte Hospitalar

---

## 📋 Índice

1. [Introdução](#introdução)
2. [Acesso ao Sistema](#acesso-ao-sistema)
3. [Dashboard Administrativo](#dashboard-administrativo)
4. [Gestão de Solicitações](#gestão-de-solicitações)
5. [Gestão de Usuários](#gestão-de-usuários)
6. [Gestão de Veículos](#gestão-de-veículos)
7. [Gestão de Motoristas](#gestão-de-motoristas)
8. [Gestão de Locais](#gestão-de-locais)
9. [Gestão de Setores](#gestão-de-setores)
10. [Histórico de Transportes](#histórico-de-transportes)
11. [Dicas e Boas Práticas](#dicas-e-boas-práticas)
12. [Solução de Problemas](#solução-de-problemas)

---

## 1. Introdução

### 1.1 Sobre o Sistema

O **Sistema de Transporte Hospitalar** é uma plataforma completa para gerenciar solicitações de transporte de pacientes, recursos (veículos e motoristas), usuários e histórico de serviços prestados.

### 1.2 Perfil de Administrador

Como **administrador**, você tem acesso completo ao sistema, incluindo:
- ✅ Aprovar ou recusar solicitações
- ✅ Alocar veículos e motoristas
- ✅ Gerenciar usuários, veículos, motoristas, locais e setores
- ✅ Visualizar relatórios e estatísticas
- ✅ Acessar histórico completo de transportes
- ✅ Gerar PDFs de solicitações

---

## 2. Acesso ao Sistema

### 2.1 Login

1. Acesse a página de login do sistema
2. Informe seu **email** e **senha**
3. Clique em **"Entrar"**

**⚠️ Importante:** 
- Use as credenciais fornecidas pelo administrador principal
- Em caso de esquecimento de senha, entre em contato com o suporte técnico

### 2.2 Primeiro Acesso

Na primeira execução do sistema, um usuário administrador padrão é criado automaticamente:
- **Email:** `admin@admin.com`
- **Senha:** `admin123`

**🔒 IMPORTANTE:** Altere a senha padrão imediatamente após o primeiro acesso!

---

## 3. Dashboard Administrativo

### 3.1 Visão Geral

Ao fazer login como administrador, você verá o **Dashboard Administrativo** com:

#### 3.1.1 Alertas Administrativos

O sistema exibe alertas automáticos sobre:
- ⚠️ **Solicitações Pendentes:** Quantidade de solicitações aguardando aprovação
- 🚨 **Solicitações Urgentes:** Solicitações com prioridade URGENTE pendentes
- 📅 **Solicitações do Dia:** Solicitações agendadas para hoje

#### 3.1.2 Recursos do Sistema

Cartões informativos mostram:
- 👥 **Usuários:** Total de usuários e usuários ativos
- 🚗 **Veículos:** Total de veículos ativos
- 👨‍💼 **Motoristas:** Total de motoristas ativos
- 📊 **Eficiência:** Percentual de solicitações concluídas

#### 3.1.3 Estatísticas de Solicitações

Métricas detalhadas:
- **Total de Solicitações**
- **Pendentes** (aguardando aprovação)
- **Em Andamento**
- **Concluídas**
- **Recusadas**

### 3.2 Navegação

O dashboard possui **8 abas principais**:

1. 📊 **Dashboard** - Visão geral e estatísticas
2. 📋 **Solicitações** - Gestão de solicitações
3. 👥 **Usuários** - Gestão de usuários
4. 🚗 **Veículos** - Gestão da frota
5. 👨‍💼 **Motoristas** - Gestão de motoristas
6. 🏥 **Locais** - Gestão de locais de origem/destino
7. 🏢 **Setores** - Gestão de setores do hospital
8. 📚 **Histórico** - Histórico de transportes realizados

---

## 4. Gestão de Solicitações

### 4.1 Visualizar Solicitações

1. Acesse a aba **"📋 Solicitações"**
2. Use os **filtros** para encontrar solicitações específicas:
   - **Status:** Todos, aguardando, em andamento, concluído, recusado
   - **Prioridade:** Todas, BAIXA, MÉDIA, ALTA, URGENTE
   - **Data:** Selecione uma data específica
3. Clique em **"🔄 Limpar Filtros"** para remover todos os filtros

### 4.2 Detalhes da Solicitação

Cada solicitação exibe:
- **ID da Solicitação**
- **Nome do Passageiro**
- **Data e Hora do Embarque**
- **Tipo de Transporte**
- **Prioridade**
- **Status**
- **Setor Solicitante**
- **Local de Partida e Destino**
- **Veículo e Motorista Alocados** (se houver)
- **Descrição e Observações**

### 4.3 Aprovar Solicitação

**Quando:** Solicitações com status "aguardando"

**Passos:**
1. Localize a solicitação na lista
2. Expanda os detalhes clicando no nome da solicitação
3. Clique no botão **"✅ Aprovar #[ID]"**
4. A solicitação será alterada para status **"em andamento"**

**⚠️ Importante:** 
- Antes de aprovar, verifique se há veículo e motorista disponíveis
- Solicitações urgentes devem ser priorizadas

### 4.4 Recusar Solicitação

**Quando:** Solicitações que não podem ser atendidas

**Passos:**
1. Localize a solicitação
2. Expanda os detalhes
3. Clique no botão **"❌ Recusar #[ID]"**
4. Adicione **observações** explicando o motivo da recusa (recomendado)
5. A solicitação será marcada como **"recusado"**

### 4.5 Editar Alocação de Recursos

**Quando:** Solicitações com status "aguardando"

**Passos:**
1. Expanda os detalhes da solicitação
2. Clique em **"✏️ Editar Veículo/Motorista"**
3. Um formulário de edição será exibido
4. Altere os campos desejados:
   - **Prioridade:** BAIXA, MÉDIA, ALTA, URGENTE
   - **Veículo:** Selecione um veículo da lista
   - **Placa:** Preenchida automaticamente baseada no veículo
   - **Motorista:** Selecione um motorista da lista
5. Clique em **"💾 Salvar Alterações"**
6. Ou clique em **"❌ Cancelar"** para descartar as alterações

**💡 Dica:** A placa é preenchida automaticamente quando você seleciona um veículo.

### 4.6 Alocar Veículo e Motorista

**Quando:** Solicitação aprovada (em andamento) sem recursos alocados

**Passos:**
1. Expanda os detalhes da solicitação
2. Na seção **"Alocar Recursos"**:
   - Selecione um **veículo** da lista
   - Selecione um **motorista** da lista
3. Clique em **"Alocar #[ID]"**
4. Os recursos serão vinculados à solicitação

**⚠️ Validação:** 
- Ambos os campos (veículo e motorista) são obrigatórios
- Apenas veículos e motoristas **ativos** aparecem na lista

### 4.7 Marcar como Concluído

**Quando:** O transporte foi realizado com sucesso

**Passos:**
1. Localize a solicitação com status "em andamento"
2. Expanda os detalhes
3. Clique em **"Marcar como Concluído #[ID]"**
4. A solicitação será movida para o **histórico** e marcada como "concluído"

**📝 Nota:** Solicitações concluídas são automaticamente registradas no histórico permanente.

### 4.8 Adicionar Observações Administrativas

**Quando:** Qualquer momento durante o processamento da solicitação

**Passos:**
1. Expanda os detalhes da solicitação
2. No campo **"Observações para #[ID]"**, digite suas observações
3. Clique em **"💬 Salvar Observações #[ID]"**
4. As observações serão salvas e visíveis para o usuário solicitante

**💡 Uso Recomendado:**
- Explicar motivo de recusa
- Instruções especiais para o motorista
- Informações sobre alterações de horário
- Observações sobre condições do paciente

### 4.9 Gerar PDF da Solicitação

**Quando:** Qualquer solicitação

**Passos:**
1. Expanda os detalhes da solicitação
2. Clique no botão **"📄 Gerar PDF"**
3. Aguarde a geração do PDF
4. Clique em **"💾 Download PDF"** para baixar o arquivo

**📄 Conteúdo do PDF:**
- Dados completos da solicitação
- Informações do passageiro
- Detalhes do transporte
- Veículo e motorista alocados
- Observações administrativas

---

## 5. Gestão de Usuários

### 5.1 Visualizar Usuários

1. Acesse a aba **"👥 Usuários"**
2. Uma lista de todos os usuários será exibida com:
   - Nome e email
   - Telefone (se cadastrado)
   - Perfil (user/admin)
   - Status (ativo/inativo)
   - Data do último login

### 5.2 Criar Novo Usuário

**Passos:**
1. Clique no expansor **"Criar Novo Usuário"**
2. Preencha o formulário:
   - **Nome Completo:** *obrigatório*
   - **Email:** *obrigatório* (deve ser único)
   - **Telefone:** *opcional* (formato: (XX) XXXXX-XXXX)
   - **Senha:** *obrigatório*
   - **Perfil:** Selecione "user" ou "admin"
3. Clique em **"Criar Usuário"**

**✅ Validações:**
- Email deve ser único no sistema
- Todos os campos obrigatórios devem ser preenchidos
- Senha deve ter pelo menos 6 caracteres (recomendado)

### 5.3 Editar Usuário

**Passos:**
1. Localize o usuário na lista
2. Clique no botão **"✏️ Editar"**
3. Um formulário de edição será exibido
4. Altere os campos desejados:
   - **Perfil:** user ou admin
   - **Status:** ativo ou inativo
   - **Telefone:** atualize se necessário
5. Clique em **"💾 Salvar"** para confirmar
6. Ou clique em **"❌ Cancelar"** para descartar

**⚠️ Importante:**
- Não é possível alterar nome e email (criar novo usuário se necessário)
- Alterar o status para "inativo" impede o login do usuário
- Alterar o perfil para "admin" concede acesso administrativo completo

### 5.4 Boas Práticas

- ✅ Mantenha apenas usuários necessários como administradores
- ✅ Desative usuários que não utilizam mais o sistema
- ✅ Verifique regularmente a lista de usuários ativos
- ✅ Use telefones para facilitar contato em emergências

---

## 6. Gestão de Veículos

### 6.1 Visualizar Veículos

1. Acesse a aba **"🚗 Veículos"**
2. Uma lista de todos os veículos será exibida com:
   - Nome do veículo
   - Placa
   - Tipo de veículo
   - Capacidade de passageiros
   - Quilometragem atual
   - Status (ativo/inativo)

### 6.2 Adicionar Novo Veículo

**Passos:**
1. Clique no expansor **"Adicionar Novo Veículo"**
2. Preencha o formulário:
   - **Nome do Veículo:** *obrigatório* (ex: "Ambulância 01")
   - **Placa:** *obrigatório* (deve ser única)
   - **Tipo:** Selecione (Caminhão, Van, Ambulância, Ônibus, Carro)
   - **Capacidade de Passageiros:** *obrigatório* (1 a 50)
   - **Quilometragem Atual:** *obrigatório* (0 ou superior)
3. Clique em **"Adicionar Veículo"**

**✅ Validações:**
- Placa deve ser única no sistema
- Capacidade deve ser entre 1 e 50 passageiros

### 6.3 Editar Veículo

**Passos:**
1. Localize o veículo na lista
2. Clique no botão **"✏️ Editar"**
3. Altere os campos desejados:
   - Tipo de veículo
   - Capacidade de passageiros
   - Quilometragem atual
   - Status (ativo/inativo)
   - Observações
4. Clique em **"💾 Salvar"** para confirmar

**⚠️ Importante:**
- Não é possível alterar nome e placa (criar novo veículo se necessário)
- Desativar um veículo impede sua seleção em novas solicitações
- Atualize a quilometragem regularmente para manutenção preventiva

### 6.4 Boas Práticas

- ✅ Mantenha informações atualizadas sobre quilometragem
- ✅ Desative veículos em manutenção
- ✅ Verifique a capacidade antes de alocar veículos
- ✅ Use nomes descritivos para facilitar identificação

---

## 7. Gestão de Motoristas

### 7.1 Visualizar Motoristas

1. Acesse a aba **"👨‍💼 Motoristas"**
2. Uma lista de todos os motoristas será exibida com:
   - Nome
   - CNH (categoria e número)
   - Validade da CNH
   - Telefone
   - Disponibilidade
   - Status (ativo/inativo)

### 7.2 Adicionar Novo Motorista

**Passos:**
1. Clique no expansor **"Adicionar Novo Motorista"**
2. Preencha o formulário:
   - **Nome:** *obrigatório*
   - **CNH Categoria:** *obrigatório* (ex: B, C, D, E)
   - **CNH Número:** *obrigatório* (deve ser único)
   - **Validade da CNH:** *obrigatório* (selecione a data)
   - **Telefone:** *opcional*
   - **Disponibilidade:** *opcional* (ex: "Segunda a Sexta")
   - **Vincular a Usuário:** *opcional* (selecione um usuário existente)
3. Clique em **"Adicionar Motorista"**

**✅ Validações:**
- CNH número deve ser único no sistema
- Validade da CNH não pode ser no passado

### 7.3 Editar Motorista

**Passos:**
1. Localize o motorista na lista
2. Clique no botão **"✏️ Editar"**
3. Altere os campos desejados:
   - CNH categoria
   - Validade da CNH
   - Telefone
   - Disponibilidade
   - Status (ativo/inativo)
   - Observações
4. Clique em **"💾 Salvar"** para confirmar

**⚠️ Importante:**
- Verifique regularmente a validade das CNHs
- Desative motoristas com CNH vencida
- Atualize a disponibilidade conforme necessário

### 7.4 Boas Práticas

- ✅ Verifique a validade das CNHs mensalmente
- ✅ Mantenha telefones atualizados para contato rápido
- ✅ Registre a disponibilidade dos motoristas
- ✅ Vincule motoristas a usuários quando apropriado

---

## 8. Gestão de Locais

### 8.1 Visualizar Locais

1. Acesse a aba **"🏥 Locais"**
2. Uma lista de todos os locais será exibida com:
   - Hospital
   - Nome do local
   - Endereço
   - Telefone
   - Status (ativo/inativo)

### 8.2 Adicionar Novo Local

**Passos:**
1. Clique no expansor **"Adicionar Novo Local"**
2. Preencha o formulário:
   - **Hospital:** *obrigatório*
   - **Nome:** *obrigatório* (ex: "Entrada Principal", "Pronto Socorro")
   - **Endereço:** *opcional*
   - **Telefone:** *opcional*
   - **Observações:** *opcional*
3. Clique em **"Adicionar Local"**

### 8.3 Editar Local

**Passos:**
1. Localize o local na lista
2. Clique no botão **"✏️ Editar"**
3. Altere os campos desejados
4. Clique em **"💾 Salvar"** para confirmar

**⚠️ Importante:**
- Desative locais que não são mais utilizados
- Mantenha endereços atualizados para facilitar navegação

---

## 9. Gestão de Setores

### 9.1 Visualizar Setores

1. Acesse a aba **"🏢 Setores"**
2. Uma lista de todos os setores será exibida com:
   - Nome do setor
   - Email do setor
   - Status (ativo/inativo)

### 9.2 Adicionar Novo Setor

**Passos:**
1. Clique no expansor **"Adicionar Novo Setor"**
2. Preencha o formulário:
   - **Nome do Setor:** *obrigatório* (ex: "UTI", "Pronto Socorro")
   - **Email do Setor:** *opcional*
3. Clique em **"Adicionar Setor"**

### 9.3 Editar Setor

**Passos:**
1. Localize o setor na lista
2. Clique no botão **"✏️ Editar"**
3. Altere os campos desejados
4. Clique em **"💾 Salvar"** para confirmar

**⚠️ Importante:**
- Setores são usados para identificar quem solicitou o transporte
- Mantenha emails atualizados para notificações

---

## 10. Histórico de Transportes

### 10.1 Visualizar Histórico

1. Acesse a aba **"📚 Histórico"**
2. O histórico mostra todas as solicitações **concluídas**
3. Use os **filtros** para encontrar registros específicos:
   - **Data:** Selecione um período
   - **Status:** Filtre por status do histórico
   - **Motorista:** Filtre por motorista específico

### 10.2 Informações do Histórico

Cada registro histórico contém:
- **ID da Solicitação Original**
- **Data e Hora de Saída**
- **Hora de Retorno** (se aplicável)
- **Setor**
- **Destino**
- **Prioridade**
- **Tipo de Transporte**
- **Veículo e Placa**
- **Motorista**
- **Status**
- **Observações**

### 10.3 Estatísticas do Histórico

O sistema exibe estatísticas sobre:
- Total de transportes realizados
- Distribuição por tipo de transporte
- Distribuição por prioridade
- Transportes por motorista
- Transportes por veículo

### 10.4 Exportar Dados

**Funcionalidade:** Exportar histórico para análise externa

**💡 Uso:**
- Relatórios gerenciais
- Análise de desempenho
- Planejamento de recursos
- Auditoria

---

## 11. Dicas e Boas Práticas

### 11.1 Fluxo de Trabalho Recomendado

1. **Manhã:** Verificar solicitações pendentes e urgentes
2. **Durante o dia:** Aprovar solicitações e alocar recursos
3. **Tarde:** Verificar solicitações do dia seguinte
4. **Final do dia:** Marcar transportes concluídos

### 11.2 Priorização

**Ordem de prioridade:**
1. 🚨 **URGENTE** - Atender imediatamente
2. 🟠 **ALTA** - Atender no mesmo dia
3. 🟡 **MÉDIA** - Atender em até 2 dias
4. 🟢 **BAIXA** - Atender conforme disponibilidade

### 11.3 Gestão de Recursos

- ✅ Verifique disponibilidade antes de alocar
- ✅ Evite sobrecarregar veículos e motoristas
- ✅ Mantenha informações atualizadas
- ✅ Planeje alocações com antecedência

### 11.4 Comunicação

- ✅ Adicione observações claras e objetivas
- ✅ Informe alterações aos usuários solicitantes
- ✅ Documente motivos de recusa
- ✅ Mantenha histórico de comunicações

### 11.5 Segurança

- ✅ Não compartilhe suas credenciais
- ✅ Faça logout ao sair do sistema
- ✅ Verifique dados antes de aprovar
- ✅ Mantenha backups regulares (se aplicável)

---

## 12. Solução de Problemas

### 12.1 Problemas Comuns

#### Não consigo fazer login
- ✅ Verifique se o email e senha estão corretos
- ✅ Verifique se seu usuário está ativo
- ✅ Entre em contato com o suporte técnico

#### Solicitação não aparece na lista
- ✅ Verifique os filtros aplicados
- ✅ Limpe os filtros e tente novamente
- ✅ Verifique se a solicitação foi criada corretamente

#### Não consigo alocar veículo/motorista
- ✅ Verifique se há veículos/motoristas ativos cadastrados
- ✅ Verifique se o veículo/motorista não está já alocado
- ✅ Verifique se a solicitação está no status correto

#### PDF não gera
- ✅ Verifique se a biblioteca está instalada
- ✅ Tente novamente após alguns segundos
- ✅ Entre em contato com o suporte técnico

### 12.2 Contato com Suporte

Em caso de problemas não resolvidos:
- **Email:** suporte@transp-system.com
- **Telefone:** (85) 99999-9999
- **Horário:** Segunda a Sexta, 8h às 18h

---

## 📝 Conclusão

Este manual cobre todas as funcionalidades disponíveis para administradores do Sistema de Transporte Hospitalar. Para dúvidas adicionais ou sugestões de melhoria, entre em contato com a equipe de suporte.

**Última atualização:** Dezembro 2024

---

**Desenvolvido com ❤️ para a saúde pública**

