# 📋 Guia de Versionamento - Git

## ✅ **ARQUIVOS INCLUÍDOS NO REPOSITÓRIO**

### 🔧 **Código Principal**
- `main.py` - API FastAPI principal
- `src/test_generator_agent.py` - Agente gerador
- `requirements.txt` - Dependências

### 🎨 **Frontend**
- `frontend/index.html` - Interface web
- `frontend/styles.css` - Estilos
- `frontend/script.js` - JavaScript
- `frontend/README.md` - Documentação

### 📝 **Exemplos**
- `examples/funcoes_matematicas.py` - Funções matemáticas
- `examples/funcoes_strings.py` - Funções de strings

### 🧪 **Testes Principais**
- `tests/test_funcoes_matematicas.py` - Testes matemáticos
- `tests/test_funcoes_strings.py` - Testes de strings  
- `tests/test_calculadora.py` - Exemplo de testes

### 📚 **Documentação**
- `README.md` - Documentação principal
- `COMANDOS.md` - Lista de comandos
- `PROJETO_CONCLUIDO.md` - Resumo implementação
- `FRONTEND_COMPLETO.md` - Detalhes frontend
- `README_COMPLETO.md` - Versão executiva

### 🚀 **Scripts**
- `start.sh` - Script de execução
- `check-system.sh` - Verificação sistema

### ⚙️ **Configuração**
- `.env.example` - Modelo de configuração
- `.gitignore` - Regras do Git

---

## ❌ **ARQUIVOS IGNORADOS (NÃO VERSIONADOS)**

### 🔑 **Segurança**
- `.env` - Credenciais reais
- `*.key` - Chaves SSL/API
- `secrets.json` - Dados sensíveis

### 🐍 **Python Cache**
- `__pycache__/` - Cache Python
- `*.pyc` - Bytecode compilado
- `.pytest_cache/` - Cache pytest
- `venv/` - Ambiente virtual

### 📁 **Temporários**
- `*.log` - Arquivos de log
- `tmp/`, `temp/` - Diretórios temporários
- `uploads/` - Arquivos enviados
- `downloads/` - Downloads temporários

### 🧪 **Testes Gerados**
- `tests/test_*.py` (exceto os principais)
- Arquivos de teste criados automaticamente
- Relatórios de cobertura

### 💻 **IDE/OS**
- `.vscode/` - Configurações VS Code
- `.idea/` - Configurações PyCharm
- `.DS_Store` - Arquivos macOS
- `Thumbs.db` - Miniaturas Windows

### 📊 **Build/Deploy**
- `dist/` - Distribuição
- `build/` - Arquivos compilados
- `htmlcov/` - Relatórios HTML

---

## 🔧 **COMANDOS GIT ÚTEIS**

### **Verificar Status**
```bash
# Status atual
git status

# Arquivos ignorados
git status --ignored

# Diferenças
git diff
```

### **Adicionar Arquivos**
```bash
# Adicionar específicos
git add main.py src/ frontend/

# Adicionar tudo (cuidado!)
git add .

# Adicionar por tipo
git add *.py *.md
```

### **Commits**
```bash
# Commit com mensagem
git commit -m "feat: implementar geração de testes"

# Commit detalhado
git commit -m "feat: adicionar frontend

- Interface web responsiva
- 3 formas de input
- Syntax highlighting
- Download de resultados"
```

### **Branches**
```bash
# Criar branch
git checkout -b feature/nova-funcionalidade

# Mudar branch
git checkout main

# Listar branches
git branch -a
```

### **Limpeza**
```bash
# Remover arquivos não rastreados
git clean -fd

# Resetar mudanças
git checkout -- .

# Remover cache
git rm -r --cached __pycache__/
```

---

## 🚨 **REGRAS IMPORTANTES**

### ✅ **SEMPRE VERSIONAR**
- Código fonte (.py)
- Documentação (.md)
- Configurações (.example)
- Scripts (.sh)
- Frontend (html, css, js)

### ❌ **NUNCA VERSIONAR**
- Credenciais (.env)
- Cache Python (__pycache__)
- Logs (*.log)
- Ambiente virtual (venv/)
- Arquivos temporários

### 🔍 **VERIFICAR ANTES DE COMMIT**
```bash
# Verificar o que será commitado
git diff --staged

# Verificar arquivos grandes
find . -size +1M -type f

# Verificar credenciais
grep -r "api.key\|password\|secret" --exclude-dir=venv .
```

---

## 📝 **MENSAGENS DE COMMIT**

### **Padrão Recomendado**
```
tipo(escopo): descrição breve

Descrição detalhada opcional

- Item 1
- Item 2
```

### **Tipos**
- `feat`: Nova funcionalidade
- `fix`: Correção de bug
- `docs`: Documentação
- `style`: Formatação
- `refactor`: Refatoração
- `test`: Testes
- `chore`: Manutenção

### **Exemplos**
```bash
git commit -m "feat(api): adicionar endpoint upload arquivo"
git commit -m "fix(frontend): corrigir syntax highlighting"
git commit -m "docs: atualizar README com instruções"
git commit -m "test: adicionar testes matemáticos"
```

---

## 🔄 **WORKFLOW RECOMENDADO**

1. **Verificar status**: `git status`
2. **Verificar diferenças**: `git diff`
3. **Adicionar arquivos**: `git add arquivo1 arquivo2`
4. **Verificar staged**: `git diff --staged`
5. **Commit**: `git commit -m "tipo: mensagem"`
6. **Push**: `git push origin main`

---

## 🆘 **PROBLEMAS COMUNS**

### **Arquivo ignorado foi commitado**
```bash
# Remover do cache
git rm --cached arquivo.log

# Atualizar .gitignore
echo "*.log" >> .gitignore

# Commit
git commit -m "chore: ignorar arquivos de log"
```

### **Credenciais foram commitadas**
```bash
# URGENTE: Revogar credenciais
# Remover arquivo
git rm --cached .env

# Adicionar ao .gitignore
echo ".env" >> .gitignore

# Commit
git commit -m "fix: remover credenciais do repositório"
```

### **Cache muito grande**
```bash
# Limpar cache Python
find . -name "__pycache__" -exec rm -rf {} +
find . -name "*.pyc" -delete

# Atualizar .gitignore
git add .gitignore
git commit -m "chore: melhorar gitignore"
```

---

Este arquivo serve como guia para manter um repositório Git limpo e organizado! 🚀