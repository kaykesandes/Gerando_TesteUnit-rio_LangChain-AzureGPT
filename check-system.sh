#!/bin/bash

# 🔍 Script de Verificação do Sistema - Agente Gerador de Testes Unitários

echo "🔍 Verificação do Sistema"
echo "========================="
echo ""

# Função para check com emoji
check_status() {
    if [ $1 -eq 0 ]; then
        echo "✅ $2"
    else
        echo "❌ $2"
    fi
}

# Verificar Python
echo "📍 Verificando Python..."
python3 --version > /dev/null 2>&1
check_status $? "Python 3 instalado"

python3 -c "import sys; exit(0 if sys.version_info >= (3, 10) else 1)" 2>/dev/null
check_status $? "Python 3.10+ disponível"

# Verificar pip
pip --version > /dev/null 2>&1
check_status $? "pip disponível"

# Verificar Git
git --version > /dev/null 2>&1
check_status $? "Git instalado"

echo ""

# Verificar estrutura do projeto
echo "📁 Verificando estrutura do projeto..."

[ -f "main.py" ]
check_status $? "main.py existe"

[ -f "requirements.txt" ]
check_status $? "requirements.txt existe"

[ -f ".env.example" ]
check_status $? ".env.example existe"

[ -d "src" ]
check_status $? "Diretório src/ existe"

[ -f "src/test_generator_agent.py" ]
check_status $? "Agente existe (src/test_generator_agent.py)"

[ -d "examples" ]
check_status $? "Diretório examples/ existe"

[ -d "frontend" ]
check_status $? "Diretório frontend/ existe"

[ -f "frontend/index.html" ]
check_status $? "Frontend existe (frontend/index.html)"

echo ""

# Verificar ambiente virtual
echo "🐍 Verificando ambiente virtual..."

if [ -d "venv" ]; then
    echo "✅ Ambiente virtual existe"
    
    if [ -f "venv/bin/activate" ]; then
        echo "✅ Script de ativação encontrado"
        
        # Ativar e verificar dependências
        source venv/bin/activate
        
        pip show fastapi > /dev/null 2>&1
        check_status $? "FastAPI instalado"
        
        pip show uvicorn > /dev/null 2>&1
        check_status $? "uvicorn instalado"
        
        pip show requests > /dev/null 2>&1
        check_status $? "requests instalado"
        
        pip show pytest > /dev/null 2>&1
        check_status $? "pytest instalado"
        
        pip show python-dotenv > /dev/null 2>&1
        check_status $? "python-dotenv instalado"
        
    else
        echo "❌ Script de ativação não encontrado"
    fi
else
    echo "❌ Ambiente virtual não existe"
fi

echo ""

# Verificar configuração
echo "⚙️  Verificando configuração..."

if [ -f ".env" ]; then
    echo "✅ Arquivo .env existe"
    
    if grep -q "AZURE_OPENAI_API_KEY=" .env; then
        echo "✅ AZURE_OPENAI_API_KEY configurado"
    else
        echo "❌ AZURE_OPENAI_API_KEY não configurado"
    fi
    
    if grep -q "AZURE_OPENAI_ENDPOINT=" .env; then
        echo "✅ AZURE_OPENAI_ENDPOINT configurado"
    else
        echo "❌ AZURE_OPENAI_ENDPOINT não configurado"
    fi
    
    if grep -q "AZURE_OPENAI_DEPLOYMENT_NAME=" .env; then
        echo "✅ AZURE_OPENAI_DEPLOYMENT_NAME configurado"
    else
        echo "❌ AZURE_OPENAI_DEPLOYMENT_NAME não configurado"
    fi
else
    echo "❌ Arquivo .env não existe"
fi

echo ""

# Verificar se a API está rodando
echo "🌐 Verificando se a API está rodando..."

curl -s http://localhost:8000/ > /dev/null 2>&1
if [ $? -eq 0 ]; then
    echo "✅ API está rodando em http://localhost:8000"
    
    # Verificar status detalhado
    status_response=$(curl -s http://localhost:8000/status 2>/dev/null)
    if echo "$status_response" | grep -q '"status":"online"'; then
        echo "✅ API está online"
    else
        echo "⚠️  API rodando mas pode ter problemas"
    fi
    
    if echo "$status_response" | grep -q '"agente_inicializado":true'; then
        echo "✅ Agente IA inicializado"
    else
        echo "❌ Agente IA não inicializado"
    fi
    
else
    echo "❌ API não está rodando"
fi

echo ""

# Verificar testes
echo "🧪 Verificando testes..."

if [ -d "tests" ]; then
    echo "✅ Diretório tests/ existe"
    
    test_files=$(find tests -name "test_*.py" | wc -l)
    echo "📊 $test_files arquivo(s) de teste encontrado(s)"
    
    if [ "$test_files" -gt 0 ]; then
        echo "🔍 Tentando executar um teste rápido..."
        source venv/bin/activate 2>/dev/null
        python -m pytest tests/ --collect-only -q > /dev/null 2>&1
        check_status $? "Testes podem ser coletados"
    fi
else
    echo "❌ Diretório tests/ não existe"
fi

echo ""

# Resumo
echo "📋 RESUMO"
echo "========="

if [ -f ".env" ] && [ -d "venv" ] && [ -f "main.py" ]; then
    echo "🎉 Projeto parece estar configurado corretamente!"
    echo ""
    echo "🚀 Para iniciar o projeto:"
    echo "   ./start.sh"
    echo ""
    echo "🌐 Ou manualmente:"
    echo "   source venv/bin/activate"
    echo "   uvicorn main:app --reload --host 0.0.0.0 --port 8000"
else
    echo "⚠️  Projeto precisa de configuração adicional"
    echo ""
    echo "📝 Passos necessários:"
    
    if [ ! -d "venv" ]; then
        echo "   1. Criar ambiente virtual: python3 -m venv venv"
    fi
    
    if [ ! -f ".env" ]; then
        echo "   2. Configurar .env: cp .env.example .env"
    fi
    
    echo "   3. Seguir instruções no README.md"
fi

echo ""
echo "📚 Documentação completa: README.md"
echo "🆘 Em caso de problemas, verifique os logs e a documentação"