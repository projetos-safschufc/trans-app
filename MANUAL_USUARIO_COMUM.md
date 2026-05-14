# 📗 Manual do Usuário Comum
## Sistema de Transporte Hospitalar

---

## 📋 Índice

1. [Introdução](#introdução)
2. [Acesso ao Sistema](#acesso-ao-sistema)
3. [Dashboard do Usuário](#dashboard-do-usuário)
4. [Criar Nova Solicitação](#criar-nova-solicitação)
5. [Visualizar Minhas Solicitações](#visualizar-minhas-solicitações)
6. [Entender os Status](#entender-os-status)
7. [Dicas e Boas Práticas](#dicas-e-boas-práticas)
8. [Solução de Problemas](#solução-de-problemas)

---

## 1. Introdução

### 1.1 Sobre o Sistema

O **Sistema de Transporte Hospitalar** permite que você solicite transportes para pacientes de forma rápida e organizada. O sistema gerencia todo o processo desde a solicitação até a conclusão do transporte.

### 1.2 O que Você Pode Fazer

Como **usuário comum**, você pode:
- ✅ Criar novas solicitações de transporte
- ✅ Visualizar suas solicitações anteriores
- ✅ Acompanhar o status das solicitações
- ✅ Ver detalhes completos de cada solicitação
- ✅ Filtrar e buscar suas solicitações

### 1.3 O que Você NÃO Pode Fazer

- ❌ Aprovar ou recusar solicitações (apenas administradores)
- ❌ Alocar veículos ou motoristas (apenas administradores)
- ❌ Gerenciar outros usuários (apenas administradores)
- ❌ Ver solicitações de outros usuários (apenas suas próprias)

---

## 2. Acesso ao Sistema

### 2.1 Login

1. Acesse a página de login do sistema
2. Informe seu **email** e **senha**
3. Clique em **"Entrar"**

**⚠️ Importante:** 
- Use as credenciais fornecidas pelo administrador
- Em caso de esquecimento de senha, entre em contato com o administrador do sistema

### 2.2 Primeiro Acesso

Se você recebeu credenciais de um administrador:
1. Faça login com as credenciais fornecidas
2. **Recomendado:** Solicite ao administrador para alterar sua senha após o primeiro acesso

### 2.3 Logout

Para sair do sistema:
1. Clique no botão **"🚪 Sair"** na barra lateral
2. Você será redirecionado para a página de login

---

## 3. Dashboard do Usuário

### 3.1 Visão Geral

Após fazer login, você verá o **Dashboard do Usuário** com suas informações pessoais e estatísticas.

### 3.2 Informações do Perfil

Na **barra lateral**, você verá:
- **Nome:** Seu nome completo
- **Email:** Seu endereço de email
- **Perfil:** Usuário comum

### 3.3 Métricas Principais

O dashboard exibe **5 métricas principais**:

1. **Total** - Total de solicitações que você criou
2. **🟡 Pendentes** - Solicitações aguardando aprovação
3. **🔵 Em Andamento** - Solicitações aprovadas e em execução
4. **🟢 Concluídas** - Solicitações finalizadas com sucesso
5. **🔴 Recusadas** - Solicitações que foram recusadas

### 3.4 Alertas e Notificações

O sistema exibe alertas automáticos:
- ⚠️ **Aviso:** Se você tem solicitações pendentes
- ℹ️ **Info:** Se você tem solicitações em andamento

### 3.5 Gráfico de Status

Um gráfico de barras mostra a distribuição das suas solicitações por status, facilitando a visualização rápida.

### 3.6 Solicitações Recentes

As **5 solicitações mais recentes** são exibidas com:
- Nome do passageiro
- Tipo de transporte
- Data e hora do embarque
- Status atual
- Prioridade
- ID da solicitação

### 3.7 Navegação

O dashboard possui **3 abas principais**:

1. 📊 **Dashboard** - Visão geral e estatísticas
2. 📝 **Nova Solicitação** - Criar nova solicitação
3. 📋 **Minhas Solicitações** - Ver todas as suas solicitações

---

## 4. Criar Nova Solicitação

### 4.1 Acessar o Formulário

1. Clique na aba **"📝 Nova Solicitação"**
2. Um formulário completo será exibido

### 4.2 Preencher os Dados

#### 4.2.1 Dados do Paciente/Passageiro

**Campos obrigatórios (*):**

- **Setor Solicitante:** Selecione o setor que está solicitando o transporte
- **Nome do Paciente/Passageiro:** *obrigatório* - Nome completo do paciente
- **Veículo:** *obrigatório* - Selecione um veículo disponível
- **Quantidade de Pessoas:** *obrigatório* - Incluindo acompanhantes (limitado pela capacidade do veículo)
- **Local de Destino:** *obrigatório* - Pode ser qualquer local (hospital, clínica, endereço específico)

**Campos opcionais:**

- **Local de Partida:** Selecione um local cadastrado ou deixe como "Não especificado"
- **Telefone de Contato:** Telefone para contato em caso de necessidade

**💡 Dicas:**
- O sistema mostra a capacidade máxima do veículo selecionado
- A quantidade de pessoas é automaticamente limitada pela capacidade do veículo
- O destino pode ser qualquer local do município ou outro município

#### 4.2.2 Detalhes da Viagem

**Campos obrigatórios (*):**

- **Tipo de Serviço:** *obrigatório* - Selecione:
  - Ambulatório
  - Internação
  - Consulta
  - Exame
  - Emergência
  - Transferência
  - Outros
- **Prioridade:** *obrigatório* - Selecione:
  - 🟢 **BAIXA** - Sem urgência
  - 🟡 **MÉDIA** - Urgência moderada (padrão)
  - 🟠 **ALTA** - Urgência alta
  - 🔴 **URGENTE** - Máxima urgência (deve ser para hoje)
- **Data do Embarque:** *obrigatório* - Não pode ser no passado
- **Horário do Embarque:** *obrigatório* - Horário desejado

**Campos opcionais:**

- **Horário de Retorno:** Se aplicável, horário previsto para retorno
- **Telefone:** Telefone de contato

**⚠️ Regras Importantes:**
- Solicitações **URGENTE** devem ser para **hoje**
- Data não pode ser no passado
- Horário de retorno deve ser posterior ao horário de embarque

#### 4.2.3 Informações Adicionais

**Campos opcionais:**

- **Descrição/Observações:** 
  - Detalhes sobre a necessidade de transporte
  - Condições do paciente
  - Equipamentos necessários
  - Qualquer informação relevante
  
- **Observações Médicas:** 
  - Condições médicas do paciente
  - Medicamentos em uso
  - Restrições ou cuidados especiais

**💡 Dica:** Quanto mais informações você fornecer, melhor será o atendimento!

### 4.3 Horários Disponíveis

#### 4.3.1 Visualizar Horários

O sistema mostra automaticamente os **horários disponíveis** para a data selecionada:

1. Selecione uma **data de embarque**
2. Os horários disponíveis serão exibidos automaticamente
3. Os horários são mostrados em **intervalos de 30 minutos**
4. Horários ocupados não aparecem na lista

#### 4.3.2 Atualizar Horários

Se necessário:
1. Clique no botão **"🔄 Atualizar Horários Disponíveis"**
2. Os horários serão recalculados

**💡 Informações:**
- Horários são calculados em tempo real
- Considera solicitações já agendadas
- Para hoje, mostra apenas horários futuros
- Para datas futuras, mostra horários de 0h às 23h30

### 4.4 Enviar Solicitação

#### 4.4.1 Validações Automáticas

Antes de enviar, o sistema valida:
- ✅ Todos os campos obrigatórios preenchidos
- ✅ Nome do paciente com pelo menos 3 caracteres
- ✅ Local de destino com pelo menos 3 caracteres
- ✅ Quantidade de pessoas não excede capacidade do veículo
- ✅ Data não é no passado
- ✅ Horário de retorno é posterior ao de embarque
- ✅ Solicitações urgentes são para hoje

#### 4.4.2 Enviar

1. Revise todos os dados preenchidos
2. Clique no botão **"📤 Enviar Solicitação"**
3. Aguarde a confirmação

#### 4.4.3 Confirmação

Após enviar com sucesso, você verá:
- ✅ Mensagem de sucesso
- 📋 Resumo da solicitação:
  - ID da solicitação
  - Nome do passageiro
  - Tipo de transporte
  - Data e hora
  - Prioridade
  - Status: "Aguardando aprovação"

**⚠️ Importante:** 
- Anote o **ID da solicitação** para consultas futuras
- Solicitações de alta prioridade serão processadas com urgência

### 4.5 Erros Comuns e Soluções

#### Erro: "Nome do paciente deve ter pelo menos 3 caracteres"
- **Solução:** Digite o nome completo do paciente

#### Erro: "Quantidade de pessoas excede a capacidade do veículo"
- **Solução:** Selecione um veículo com maior capacidade ou reduza a quantidade de pessoas

#### Erro: "Data do embarque não pode ser no passado"
- **Solução:** Selecione uma data atual ou futura

#### Erro: "Horário de retorno deve ser posterior ao horário de embarque"
- **Solução:** Ajuste o horário de retorno para depois do horário de embarque

#### Erro: "Solicitações urgentes devem ser para hoje"
- **Solução:** Altere a data para hoje ou mude a prioridade

#### Erro: "Nenhum veículo ativo disponível"
- **Solução:** Entre em contato com o administrador do sistema

---

## 5. Visualizar Minhas Solicitações

### 5.1 Acessar a Lista

1. Clique na aba **"📋 Minhas Solicitações"**
2. Todas as suas solicitações serão exibidas

### 5.2 Filtros Disponíveis

Use os filtros para encontrar solicitações específicas:

#### 5.2.1 Filtro por Status
- **Todos** - Mostra todas as solicitações
- **aguardando** - Apenas pendentes de aprovação
- **em andamento** - Apenas aprovadas e em execução
- **concluído** - Apenas finalizadas
- **recusado** - Apenas recusadas

#### 5.2.2 Filtro por Prioridade
- **Todas** - Todas as prioridades
- **BAIXA** - Apenas baixa prioridade
- **MÉDIA** - Apenas média prioridade
- **ALTA** - Apenas alta prioridade
- **URGENTE** - Apenas urgente

#### 5.2.3 Filtro por Data
- Selecione uma data específica para ver solicitações daquele dia

#### 5.2.4 Filtro por Tipo de Transporte
- **Todos** - Todos os tipos
- **Ambulatório** - Apenas ambulatório
- **Internação** - Apenas internação
- **Consulta** - Apenas consulta
- **Exame** - Apenas exame
- **Emergência** - Apenas emergência
- **Transferência** - Apenas transferência

### 5.3 Visualizar Detalhes

Cada solicitação exibe informações resumidas. Para ver detalhes completos:

1. Clique no expansor **"Ver detalhes da solicitação #[ID]"**
2. Informações detalhadas serão exibidas:

#### 5.3.1 Informações Gerais
- ID da solicitação
- Nome do passageiro
- Tipo de transporte
- Prioridade
- Status atual
- Quantidade de pessoas
- Telefone de contato
- Descrição

#### 5.3.2 Detalhes do Transporte
- Data e hora do embarque
- Horário de retorno (se aplicável)
- Local de partida
- Local de destino
- Veículo alocado (se aprovado)
- Motorista alocado (se aprovado)

#### 5.3.3 Observações Administrativas
- Se houver observações do administrador, elas serão exibidas aqui
- Podem incluir:
  - Motivo de recusa
  - Instruções especiais
  - Alterações de horário
  - Informações adicionais

#### 5.3.4 Histórico
- Data de criação
- Data da última atualização

### 5.4 Status das Solicitações

#### 5.4.1 🟡 Aguardando
- **Significado:** Sua solicitação foi enviada e está aguardando aprovação administrativa
- **O que fazer:** Aguarde a análise do administrador
- **Tempo estimado:** Varia conforme a prioridade

#### 5.4.2 🔵 Em Andamento
- **Significado:** Sua solicitação foi aprovada e o transporte está em execução
- **O que fazer:** Prepare o paciente para o horário agendado
- **Informações:** Veículo e motorista já foram alocados

#### 5.4.3 🟢 Concluído
- **Significado:** O transporte foi realizado com sucesso
- **O que fazer:** Nada - transporte finalizado
- **Informações:** Registrado no histórico permanente

#### 5.4.4 🔴 Recusado
- **Significado:** Sua solicitação não pôde ser atendida
- **O que fazer:** Verifique as observações administrativas para entender o motivo
- **Próximos passos:** Se necessário, crie uma nova solicitação com informações diferentes

### 5.5 Resumo Estatístico

No final da lista, um resumo estatístico mostra:
- **Total** de solicitações encontradas com os filtros aplicados
- **Pendentes**
- **Em Andamento**
- **Concluídas**

---

## 6. Entender os Status

### 6.1 Fluxo de Status

```
📝 Criada → 🟡 Aguardando → 🔵 Em Andamento → 🟢 Concluído
                              ↓
                         🔴 Recusado
```

### 6.2 Descrição Detalhada

#### 🟡 Aguardando
- **Quando:** Imediatamente após criar a solicitação
- **Duração:** Até ser analisada pelo administrador
- **Ações:** Nenhuma ação necessária da sua parte

#### 🔵 Em Andamento
- **Quando:** Após aprovação administrativa
- **Duração:** Desde a aprovação até a conclusão do transporte
- **Ações:** 
  - Verifique veículo e motorista alocados
  - Prepare o paciente para o horário
  - Esteja disponível no telefone informado

#### 🟢 Concluído
- **Quando:** Após o transporte ser realizado
- **Duração:** Permanente (registrado no histórico)
- **Ações:** Nenhuma ação necessária

#### 🔴 Recusado
- **Quando:** Administrador não pode atender a solicitação
- **Motivos comuns:**
  - Falta de recursos disponíveis
  - Dados incompletos ou incorretos
  - Conflito de horários
- **Ações:** 
  - Leia as observações administrativas
  - Se necessário, crie nova solicitação corrigindo os problemas

---

## 7. Dicas e Boas Práticas

### 7.1 Ao Criar Solicitações

#### ✅ Faça
- Preencha todos os campos obrigatórios corretamente
- Forneça informações detalhadas nas observações
- Selecione a prioridade adequada (não abuse de "URGENTE")
- Verifique os horários disponíveis antes de selecionar
- Revise os dados antes de enviar

#### ❌ Evite
- Criar solicitações duplicadas
- Usar "URGENTE" para solicitações não urgentes
- Deixar campos importantes em branco
- Selecionar horários já ocupados
- Enviar dados incorretos ou incompletos

### 7.2 Priorização Adequada

**Use URGENTE apenas para:**
- Emergências médicas reais
- Situações de risco de vida
- Transferências críticas

**Use ALTA para:**
- Consultas importantes no mesmo dia
- Transferências urgentes mas não críticas

**Use MÉDIA para:**
- Maioria das solicitações normais
- Consultas e exames agendados

**Use BAIXA para:**
- Solicitações sem urgência
- Agendamentos com antecedência

### 7.3 Informações Importantes

**Sempre informe:**
- Condições médicas relevantes
- Necessidade de equipamentos especiais
- Restrições de movimento do paciente
- Acompanhantes necessários
- Horários preferenciais

### 7.4 Planejamento

- ✅ Crie solicitações com antecedência quando possível
- ✅ Verifique disponibilidade antes de confirmar com o paciente
- ✅ Mantenha informações de contato atualizadas
- ✅ Acompanhe o status das suas solicitações regularmente

### 7.5 Comunicação

- ✅ Responda rapidamente se o administrador solicitar informações adicionais
- ✅ Informe cancelamentos o mais rápido possível
- ✅ Mantenha o telefone disponível no horário agendado

---

## 8. Solução de Problemas

### 8.1 Problemas Comuns

#### Não consigo fazer login
- ✅ Verifique se o email e senha estão corretos
- ✅ Verifique se há espaços antes ou depois do email/senha
- ✅ Entre em contato com o administrador do sistema

#### Não consigo criar uma solicitação
- ✅ Verifique se todos os campos obrigatórios estão preenchidos
- ✅ Verifique se há veículos disponíveis (entre em contato com administrador)
- ✅ Verifique se a data não é no passado
- ✅ Verifique se a quantidade de pessoas não excede a capacidade

#### Não vejo horários disponíveis
- ✅ Verifique se selecionou uma data válida
- ✅ Tente atualizar os horários usando o botão "🔄 Atualizar"
- ✅ Considere selecionar outra data
- ✅ Entre em contato com o administrador se o problema persistir

#### Minha solicitação está "aguardando" há muito tempo
- ✅ Verifique a prioridade selecionada
- ✅ Solicitações urgentes são processadas primeiro
- ✅ Entre em contato com o administrador se necessário
- ✅ Verifique se há observações administrativas

#### Minha solicitação foi recusada
- ✅ Leia as observações administrativas para entender o motivo
- ✅ Verifique se os dados estavam corretos
- ✅ Se necessário, crie uma nova solicitação corrigindo os problemas
- ✅ Entre em contato com o administrador para esclarecimentos

#### Não consigo ver minhas solicitações
- ✅ Verifique os filtros aplicados
- ✅ Limpe os filtros e tente novamente
- ✅ Verifique se você está logado com a conta correta

### 8.2 Quando Pedir Ajuda

Entre em contato com o administrador quando:
- ❓ Não conseguir resolver um problema após tentar as soluções acima
- ❓ Precisar de esclarecimentos sobre uma solicitação
- ❓ Encontrar um erro no sistema
- ❓ Tiver sugestões de melhoria

### 8.3 Informações para o Suporte

Ao pedir ajuda, forneça:
- Seu nome e email
- ID da solicitação (se aplicável)
- Descrição detalhada do problema
- Mensagens de erro (se houver)
- Passos que você tentou para resolver

---

## 📝 Conclusão

Este manual cobre todas as funcionalidades disponíveis para usuários comuns do Sistema de Transporte Hospitalar. 

**Lembre-se:**
- ✅ Preencha os formulários com cuidado
- ✅ Use a prioridade adequada
- ✅ Acompanhe o status das suas solicitações
- ✅ Entre em contato com o administrador quando necessário

Para dúvidas adicionais ou sugestões, entre em contato com o administrador do sistema.

**Última atualização:** Dezembro 2024

---

**Desenvolvido com ❤️ para a saúde pública**

