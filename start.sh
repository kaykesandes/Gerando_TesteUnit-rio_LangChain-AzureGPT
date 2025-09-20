#!/bin/bash

# 🚀 Script de Execução Rápida - Agente Gerador de Testes Unitários

echo "🤖 Agente Gerador de Testes Unitários"
echo "======================================"

# Verificar se está no diretório correto
if [ ! -f "main.py" ]; then
    echo "❌ Erro: Execute este script no diretório raiz do projeto"
    exit 1
fi

# Verificar se o ambiente virtual existe
if [ ! -d "venv" ]; then
    echo "⚠️  Ambiente virtual não encontrado. Criando..."
    python3 -m venv venv
fi

# Ativar ambiente virtual
echo "🔧 Ativando ambiente virtual..."
source venv/bin/activate

# Verificar se as dependências estão instaladas
if [ ! -f "venv/pyvenv.cfg" ] || ! pip show fastapi > /dev/null 2>&1; then
    echo "📦 Instalando dependências..."
    pip install -r requirements.txt
fi

# Verificar arquivo .env
if [ ! -f ".env" ]; then
    echo "⚠️  Arquivo .env não encontrado!"
    echo "📝 Copiando .env.example para .env..."
    cp .env.example .env
    echo ""
    echo "🔑 IMPORTANTE: Configure suas credenciais do Azure OpenAI no arquivo .env"
    echo "   - AZURE_OPENAI_API_KEY"
    echo "   - AZURE_OPENAI_ENDPOINT" 
    echo "   - AZURE_OPENAI_DEPLOYMENT_NAME"
    echo ""
    echo "❓ Deseja editar o arquivo .env agora? (y/n)"
    read -r edit_env
    if [ "$edit_env" = "y" ] || [ "$edit_env" = "Y" ]; then
        ${EDITOR:-nano} .env
    fi
    echo ""
fi

# Mostrar URLs disponíveis
echo "🌐 URLs disponíveis após iniciar:"
echo "   • Interface Web: http://localhost:8000/app"
echo "   • API Docs:      http://localhost:8000/docs"
echo "   • API Status:    http://localhost:8000/"
echo ""

# Perguntar se quer executar testes primeiro
echo "🧪 Deseja executar os testes antes de iniciar? (y/n)"
read -r run_tests
if [ "$run_tests" = "y" ] || [ "$run_tests" = "Y" ]; then
    echo "🔍 Executando testes..."
    python -m pytest tests/ -v --tb=short
    echo ""
fi

# Iniciar servidor
echo "🚀 Iniciando servidor..."
echo "   Pressione Ctrl+C para parar"
echo ""

uvicorn main:app --reload --host 0.0.0.0 --port 8000