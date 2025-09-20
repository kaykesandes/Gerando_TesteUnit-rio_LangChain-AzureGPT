# 🚀 Comandos Úteis - Agente Gerador de Testes Unitários

Este arquivo contém comandos úteis para trabalhar com o projeto.

## 🏃‍♂️ Execução Rápida

```bash
# Executar projeto automaticamente
./start.sh

# Verificar sistema antes de executar
./check-system.sh
```

## 🔧 Configuração Manual

```bash
# 1. Criar ambiente virtual
python3 -m venv venv

# 2. Ativar ambiente virtual
source venv/bin/activate

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Configurar variáveis de ambiente
cp .env.example .env
# Editar .env com suas credenciais

# 5. Executar aplicação
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

## 🧪 Testes

```bash
# Executar todos os testes
pytest tests/ -v

# Executar teste específico
pytest tests/test_funcoes_matematicas.py -v

# Executar com cobertura
pytest tests/ --cov=examples --cov-report=html

# Executar teste de uma função específica
pytest tests/test_funcoes_matematicas.py::test_soma_sucesso -v

# Executar testes e mostrar saída
pytest tests/ -v -s
```

## 🌐 API - Comandos cURL

```bash
# Status da API
curl http://localhost:8000/

# Status detalhado
curl http://localhost:8000/status

# Listar exemplos
curl http://localhost:8000/exemplos

# Gerar testes a partir de código
curl -X POST "http://localhost:8000/gerar-testes" \
  -H "Content-Type: application/json" \
  -d '{
    "codigo": "def soma(a, b):\n    return a + b",
    "nome_modulo": "exemplo"
  }'

# Upload de arquivo
curl -X POST "http://localhost:8000/upload-arquivo" \
  -F "file=@examples/funcoes_matematicas.py"

# Processar exemplo
curl -X POST "http://localhost:8000/processar-exemplo/funcoes_matematicas"
```

## 🐛 Debug e Troubleshooting

```bash
# Verificar variáveis de ambiente
cat .env

# Verificar se API está rodando
curl -I http://localhost:8000/

# Verificar logs do uvicorn
uvicorn main:app --log-level debug

# Testar imports Python
python -c "from src.test_generator_agent import TestGeneratorAgent; print('OK')"

# Verificar sintaxe de arquivo Python
python -m py_compile examples/funcoes_matematicas.py

# Verificar estrutura do projeto
tree . -I '__pycache__|venv|.git'
```

## 🔧 Desenvolvimento

```bash
# Instalar dependências de desenvolvimento
pip install black flake8 mypy

# Formatar código
black src/ examples/ tests/

# Verificar estilo
flake8 src/ examples/ tests/

# Verificar tipos
mypy src/

# Executar em modo desenvolvimento
uvicorn main:app --reload --log-level debug

# Executar em modo produção
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 📦 Deploy

```bash
# Instalar dependências para produção
pip install -r requirements.txt --no-dev

# Executar com gunicorn (produção)
gunicorn -w 4 -k uvicorn.workers.UvicornWorker main:app

# Docker (se tiver Dockerfile)
docker build -t test-generator .
docker run -p 8000:8000 test-generator

# Verificar saúde da aplicação
curl http://localhost:8000/health
```

## 🔍 Monitoramento

```bash
# Verificar processos
ps aux | grep uvicorn

# Verificar portas
netstat -tlnp | grep 8000

# Logs em tempo real
tail -f logs/app.log

# Verificar uso de recursos
htop

# Teste de carga básico
curl -X POST "http://localhost:8000/gerar-testes" \
  -H "Content-Type: application/json" \
  -d '{"codigo": "def test(): pass", "nome_modulo": "test"}' \
  --parallel --parallel-max 10 --retry 3
```

## 🧹 Limpeza

```bash
# Limpar cache Python
find . -type f -name "*.pyc" -delete
find . -type d -name "__pycache__" -delete

# Limpar arquivos temporários
rm -rf .pytest_cache/
rm -rf htmlcov/
rm -rf .coverage

# Resetar ambiente virtual
rm -rf venv/
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Limpar testes gerados
rm -f tests/test_*.py
# (Mantenha apenas os essenciais)
```

## 📊 Informações do Sistema

```bash
# Versão Python
python --version

# Versões das dependências
pip list

# Informações do sistema
uname -a

# Espaço em disco
df -h

# Memória
free -h

# Variáveis de ambiente relacionadas
env | grep -E "(PYTHON|AZURE|OPENAI)"
```

## 🆘 Resolução de Problemas Comuns

```bash
# Erro: "Module not found"
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
python -c "import sys; print('\n'.join(sys.path))"

# Erro: "Permission denied"
chmod +x start.sh check-system.sh

# Erro: "Port already in use"
lsof -ti:8000 | xargs kill -9

# Erro: "No module named 'src'"
python -m pip install -e .

# Erro de Azure OpenAI
curl -H "api-key: $AZURE_OPENAI_API_KEY" "$AZURE_OPENAI_ENDPOINT/openai/deployments?api-version=2023-05-15"
```

## 📝 URLs Importantes

- **Interface Web**: http://localhost:8000/app
- **API Docs**: http://localhost:8000/docs
- **Redoc**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json
- **Status**: http://localhost:8000/status
- **Health Check**: http://localhost:8000/

## 🎯 Comandos de Produção

```bash
# Executar com SSL
uvicorn main:app --host 0.0.0.0 --port 443 --ssl-keyfile key.pem --ssl-certfile cert.pem

# Executar com proxy reverso
uvicorn main:app --host 127.0.0.1 --port 8000 --proxy-headers

# Executar com workers múltiplos
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4

# Executar em background
nohup uvicorn main:app --host 0.0.0.0 --port 8000 > app.log 2>&1 &
```

---

## 🚀 Comando Mais Usado

Para desenvolvimento diário, use:

```bash
./start.sh
```

Para verificação rápida:

```bash
./check-system.sh
```

Para testes:

```bash
pytest tests/ -v
```