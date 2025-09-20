# 🤖 Agente Gerador de Testes Unitários

Um agente de IA que gera automaticamente testes unitários para código Python usando Azure OpenAI e FastAPI.

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![FastAPI](https:---

## 📚 Documentação Adicional

- 📖 **[COMANDOS.md](COMANDOS.md)** - Lista completa de comandos úteis
- 🎨 **[frontend/README.md](frontend/README.md)** - Documentação do frontend
- 🎉 **[PROJETO_CONCLUIDO.md](PROJETO_CONCLUIDO.md)** - Resumo da implementação
- 🚀 **[FRONTEND_COMPLETO.md](FRONTEND_COMPLETO.md)** - Detalhes do frontend

## 🔧 Scripts Úteis

- `./start.sh` - Script de execução automática
- `./check-system.sh` - Verificação do sistema
- `pytest tests/ -v` - Executar todos os testes

---

## 🐛 Solução de Problemasmg.shields.io/badge/FastAPI-0.104.1-green.svg)](https://fastapi.tiangolo.com)
[![Azure OpenAI](https://img.shields.io/badge/Azure%20OpenAI-GPT--4-orange.svg)](https://azure.microsoft.com/en-us/services/cognitive-services/openai-service/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

## 📋 Descrição

Este projeto implementa um agente inteligente que analisa código Python e gera testes unitários abrangentes usando pytest. O agente utiliza a API do Azure OpenAI para compreender o código e criar testes que cobrem casos de sucesso, falha e valores limite.

## ✨ Funcionalidades

- 🧪 **Geração automática de testes unitários** com pytest
- 🌐 **API REST** com FastAPI para integração fácil
- 🎨 **Interface web moderna** e responsiva
- 📁 **Upload de arquivos** Python para processamento
- 💬 **Interface de código** para envio de código via texto
- 📊 **Exemplos integrados** para demonstração
- 🔍 **Análise de código** com AST (Abstract Syntax Tree)
- 📋 **Documentação automática** com Swagger/OpenAPI

## 🛠️ Tecnologias Utilizadas

### Backend
- **Python 3.10+**
- **FastAPI** - Framework web moderno e rápido
- **Azure OpenAI** - Modelo de IA para geração de código
- **pytest** - Framework de testes
- **uvicorn** - Servidor ASGI
- **python-dotenv** - Gerenciamento de variáveis de ambiente

### Frontend
- **HTML5** - Estrutura semântica moderna
- **CSS3** - Estilos customizados com animações
- **JavaScript ES6+** - Lógica da aplicação
- **Bootstrap 5** - Framework CSS responsivo
- **Prism.js** - Syntax highlighting para código
- **Font Awesome** - Ícones vetoriais

## 📁 Estrutura do Projeto

```
Gerando_TesteUnit-rio_LangChain-AzureGPT/
├── 📁 frontend/                    # Interface web
│   ├── index.html                 # Página principal
│   ├── styles.css                 # Estilos customizados
│   ├── script.js                  # Lógica JavaScript
│   └── README.md                  # Documentação frontend
├── 📁 src/                        # Código principal
│   └── test_generator_agent.py    # Agente gerador de testes
├── 📁 examples/                   # Funções de exemplo
│   ├── funcoes_matematicas.py     # Operações matemáticas
│   └── funcoes_strings.py         # Manipulação de strings
├── 📁 tests/                      # Testes gerados automaticamente
│   ├── test_calculadora.py        # Testes de exemplo
│   └── test_funcoes_matematicas.py # Testes completos
├── main.py                        # API FastAPI principal
├── requirements.txt               # Dependências do projeto
├── .env                           # Variáveis de ambiente (não versionado)
├── .env.example                   # Modelo de variáveis de ambiente
└── README.md                      # Esta documentação
```

---

## 🚀 Como Executar o Projeto

### 🏃‍♂️ **Execução Rápida (Recomendado)**

Para usuários que querem começar imediatamente:

```bash
# 1. Clone o repositório
git clone https://github.com/kaykesandes/Gerando_TesteUnit-rio_LangChain-AzureGPT.git
cd Gerando_TesteUnit-rio_LangChain-AzureGPT

# 2. Execute o script automático
./start.sh
```

O script `start.sh` fará automaticamente:
- ✅ Criar ambiente virtual (se não existir)
- ✅ Instalar dependências
- ✅ Verificar configuração
- ✅ Iniciar o servidor

### 🔍 **Verificação do Sistema**

Para verificar se tudo está configurado corretamente:

```bash
./check-system.sh
```

### 📋 **Pré-requisitos**

1. **Python 3.10 ou superior**
2. **Conta Azure OpenAI** com acesso à API
3. **Git** (para clonar o repositório)

### 🔧 **Passo 1: Clonar o Repositório**

```bash
git clone https://github.com/kaykesandes/Gerando_TesteUnit-rio_LangChain-AzureGPT.git
cd Gerando_TesteUnit-rio_LangChain-AzureGPT
```

### 🐍 **Passo 2: Criar e Ativar Ambiente Virtual**

#### No Linux/Mac:
```bash
python3 -m venv venv
source venv/bin/activate
```

#### No Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

### 📦 **Passo 3: Instalar Dependências**

```bash
pip install -r requirements.txt
```

### ⚙️ **Passo 4: Configurar Variáveis de Ambiente**

1. **Copie o arquivo de exemplo:**
```bash
cp .env.example .env
```

2. **Edite o arquivo `.env` com suas credenciais do Azure OpenAI:**
```env
# Configurações do Azure OpenAI
AZURE_OPENAI_API_KEY=sua_chave_aqui
AZURE_OPENAI_ENDPOINT=https://seu-recurso.openai.azure.com
AZURE_OPENAI_API_VERSION=2023-05-15
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
```

### 🔑 **Como Obter as Credenciais do Azure OpenAI:**

1. Acesse o [Portal Azure](https://portal.azure.com)
2. Crie um recurso "Azure OpenAI"
3. Vá em "Keys and Endpoint" para obter:
   - **API Key** (AZURE_OPENAI_API_KEY)
   - **Endpoint** (AZURE_OPENAI_ENDPOINT)
4. Crie um deployment do modelo GPT-4:
   - Vá em "Model deployments"
   - Deploy um modelo (ex: gpt-4)
   - Use o nome do deployment em AZURE_OPENAI_DEPLOYMENT_NAME

### 🚀 **Passo 5: Executar a Aplicação**

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 🌐 **Passo 6: Acessar a Aplicação**

Após executar o comando acima, você pode acessar:

- **🎨 Interface Web**: http://localhost:8000/app
- **📚 Documentação da API**: http://localhost:8000/docs
- **🔧 Status da API**: http://localhost:8000/
- **📊 Status Detalhado**: http://localhost:8000/status

---

## 📖 Como Usar

### 🌐 **Via Interface Web (Recomendado)**

1. **Acesse**: http://localhost:8000/app
2. **Escolha uma das opções:**
   - **Código Personalizado**: Cole seu código Python
   - **Upload de Arquivo**: Faça upload de um arquivo .py
   - **Exemplos**: Use os exemplos pré-configurados
3. **Clique em gerar testes**
4. **Baixe ou copie** os testes gerados

### 🔧 **Via API REST**

#### **Gerar testes a partir de código:**
```bash
curl -X POST "http://localhost:8000/gerar-testes" \
  -H "Content-Type: application/json" \
  -d '{
    "codigo": "def soma(a, b):\n    return a + b",
    "nome_modulo": "calculadora"
  }'
```

#### **Upload de arquivo:**
```bash
curl -X POST "http://localhost:8000/upload-arquivo" \
  -F "file=@meu_arquivo.py"
```

#### **Processar exemplo:**
```bash
curl -X POST "http://localhost:8000/processar-exemplo/funcoes_matematicas"
```

### 🧪 **Executar Testes Gerados**

```bash
# Executar todos os testes
pytest tests/ -v

# Executar teste específico
pytest tests/test_funcoes_matematicas.py -v

# Executar com relatório de cobertura
pytest tests/ --cov=examples --cov-report=html
```

---

## � Exemplos de Uso

### 💻 **Exemplo 1: Código Simples**

**Entrada:**
```python
def soma(a, b):
    return a + b

def divisao(a, b):
    if b == 0:
        raise ValueError("Divisão por zero")
    return a / b
```

**Resultado:** Arquivo de teste completo com casos de sucesso, erro e valores limite.

### 📁 **Exemplo 2: Arquivo Python**

Faça upload de qualquer arquivo `.py` e receba testes automaticamente gerados.

### 🎯 **Exemplo 3: Exemplos Prontos**

Use os exemplos incluídos:
- **funcoes_matematicas.py**: 10 funções matemáticas
- **funcoes_strings.py**: 11 funções de manipulação de strings

---

## � Solução de Problemas

### ❌ **API não inicializa**

**Problema:** Erro "Agente não pôde ser inicializado"

**Solução:**
1. Verifique se as variáveis de ambiente estão corretas
2. Confirme se tem acesso ao Azure OpenAI
3. Teste a conectividade com a API

```bash
# Verificar configuração
curl -X GET "http://localhost:8000/status"
```

### 🔑 **Erro de autenticação**

**Problema:** Erro 401 ou "Invalid API key"

**Solução:**
1. Verifique se a API key está correta
2. Confirme se o endpoint está certo
3. Verifique se o deployment existe

### 📦 **Erro de dependências**

**Problema:** Módulos não encontrados

**Solução:**
```bash
# Reinstalar dependências
pip install -r requirements.txt --upgrade

# Verificar ambiente virtual
which python
which pip
```

### 🌐 **Frontend não carrega**

**Problema:** Interface web não acessível

**Solução:**
1. Confirme se a API está rodando
2. Acesse http://localhost:8000/app (não localhost:8000)
3. Verifique o console do navegador para erros

### 🧪 **Testes falham**

**Problema:** Testes gerados não executam

**Solução:**
```bash
# Verificar estrutura do projeto
ls -la examples/
ls -la tests/

# Executar testes individualmente
python -m pytest tests/test_funcoes_matematicas.py::test_soma_sucesso -v
```

---

## 🔧 Configuração Avançada

### 🎛️ **Personalizar Prompts**

Edite `src/test_generator_agent.py` para modificar o comportamento:

```python
self.system_prompt = """
Seu prompt personalizado aqui...
"""
```

### 🤖 **Configurar Modelo**

No arquivo `.env`:

```env
# Usar GPT-3.5 (mais rápido, menos preciso)
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-35-turbo

# Usar GPT-4 (mais lento, mais preciso)
AZURE_OPENAI_DEPLOYMENT_NAME=gpt-4
```

### 🌐 **Configurar Porta**

```bash
# Usar porta diferente
uvicorn main:app --reload --host 0.0.0.0 --port 3000
```

### 🔒 **Configurar HTTPS (Produção)**

```bash
# Com certificados SSL
uvicorn main:app --host 0.0.0.0 --port 443 --ssl-keyfile key.pem --ssl-certfile cert.pem
```

---

## 📈 Roadmap

### 🔮 **Próximas Funcionalidades**
- [ ] Suporte para classes e métodos
- [ ] Integração com mais frameworks de teste
- [ ] Interface web completa com editor avançado
- [ ] Suporte para múltiplas linguagens
- [ ] Integração CI/CD
- [ ] Métricas de qualidade de testes
- [ ] Modo offline com modelos locais

### 🤝 **Como Contribuir**
1. Fork o projeto
2. Crie uma branch (`git checkout -b feature/NovaFuncionalidade`)
3. Commit suas mudanças (`git commit -m 'Adiciona nova funcionalidade'`)
4. Push para a branch (`git push origin feature/NovaFuncionalidade`)
5. Abra um Pull Request

---

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para mais detalhes.

---

## 🆘 Suporte

### 💬 **Precisa de Ajuda?**

1. **Verifique a documentação** completa neste README
2. **Consulte os logs** da aplicação para detalhes de erro
3. **Teste a API** usando http://localhost:8000/docs
4. **Abra uma issue** no GitHub com detalhes do problema

### � **Contato**

- **GitHub**: [@kaykesandes](https://github.com/kaykesandes)
- **Projeto**: [Gerando_TesteUnit-rio_LangChain-AzureGPT](https://github.com/kaykesandes/Gerando_TesteUnit-rio_LangChain-AzureGPT)

---

## ⭐ Acknowledgments

- **Azure OpenAI** pela API de IA poderosa
- **FastAPI** pelo framework web excelente
- **pytest** pela ferramenta de testes robusta
- **Bootstrap** pelo framework CSS responsivo
- **Comunidade Python** pelo suporte e inspiração

---

## 🎉 **Projeto Pronto para Uso!**

Siga os passos acima e você terá um **Agente Gerador de Testes Unitários** funcionando em minutos!

**🚀 Comando rápido para iniciar:**
```bash
source venv/bin/activate && uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**🌐 Acesse:** http://localhost:8000/app

---

**Desenvolvido com ❤️ usando Azure OpenAI + FastAPI**