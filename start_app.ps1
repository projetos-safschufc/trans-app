# Script PowerShell para iniciar o Sistema de Transporte Hospitalar
Write-Host "Iniciando Sistema de Transporte Hospitalar..." -ForegroundColor Green
Write-Host ""

# Verificar se o ambiente virtual existe
if (-not (Test-Path ".venv")) {
    Write-Host "Criando ambiente virtual..." -ForegroundColor Yellow
    python -m venv .venv
}

# Ativar ambiente virtual
Write-Host "Ativando ambiente virtual..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1

# Instalar dependências se necessário
Write-Host "Verificando dependências..." -ForegroundColor Yellow
pip install -r requirements.txt

# Iniciar Streamlit com configurações otimizadas
Write-Host "Iniciando Streamlit..." -ForegroundColor Green
Write-Host "Acesse: http://localhost:8501" -ForegroundColor Cyan
Write-Host ""

streamlit run app.py --server.headless true --server.port 8501 --server.fileWatcherType none
