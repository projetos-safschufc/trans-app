@echo off
echo Iniciando Sistema de Transporte Hospitalar...
echo.

REM Verificar se o ambiente virtual existe
if not exist ".venv" (
    echo Criando ambiente virtual...
    python -m venv .venv
)

REM Ativar ambiente virtual
call .venv\Scripts\activate.bat

REM Instalar dependências se necessário
echo Verificando dependências...
pip install -r requirements.txt

REM Iniciar Streamlit com configurações otimizadas
echo Iniciando Streamlit...
streamlit run app.py --server.headless true --server.port 8501 --server.fileWatcherType none

pause
