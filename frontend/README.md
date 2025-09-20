# 🎨 Frontend - Agente Gerador de Testes Unitários

Interface web moderna e responsiva para o Agente Gerador de Testes Unitários.

## 🌟 Funcionalidades

### 📝 **Código Personalizado**
- Editor de código integrado
- Syntax highlighting para Python
- Validação em tempo real
- Nome de módulo personalizável

### 📤 **Upload de Arquivos**
- Suporte para arquivos .py
- Detecção automática do nome do módulo
- Drag & drop (futuro)
- Validação de tipos de arquivo

### 📁 **Exemplos Integrados**
- Lista de exemplos pré-configurados
- Processamento com um clique
- Descrições dos exemplos
- Indicadores visuais de status

### 🎯 **Interface Intuitiva**
- Design responsivo (mobile-first)
- Navegação por abas
- Indicadores de status em tempo real
- Feedback visual para todas as ações

## 🛠️ Tecnologias Utilizadas

- **HTML5** - Estrutura semântica
- **CSS3** - Estilos modernos com Flexbox/Grid
- **JavaScript ES6+** - Lógica da aplicação
- **Bootstrap 5** - Framework CSS responsivo
- **Prism.js** - Syntax highlighting
- **Font Awesome** - Ícones vetoriais

## 📂 Estrutura dos Arquivos

```
frontend/
├── index.html          # Página principal
├── styles.css          # Estilos customizados
├── script.js           # Lógica da aplicação
└── README.md          # Esta documentação
```

## 🚀 Como Usar

### 1. **Iniciar a API**
```bash
cd /home/kayke/project/Python/DataScience/Gerando_TesteUnit-rio_LangChain-AzureGPT
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### 2. **Acessar a Interface**
- **Interface Web**: http://localhost:8000/app
- **API Documentation**: http://localhost:8000/docs
- **API Status**: http://localhost:8000/

## 💡 Funcionalidades Detalhadas

### 🔄 **Status em Tempo Real**
- **API Status**: Verde (Online) / Vermelho (Offline)
- **Agente IA**: Verde (Ativo) / Vermelho (Inativo)
- **Configuração**: Verde (OK) / Amarelo (Pendente)

### 📊 **Indicadores Visuais**
- Loading spinners durante processamento
- Badges coloridos para status
- Animações suaves de transição
- Feedback visual para ações do usuário

### 📋 **Geração de Testes**
1. **Input**: Código Python ou arquivo
2. **Processing**: IA analisa e gera testes
3. **Output**: Código pytest completo
4. **Actions**: Copiar, baixar, visualizar

### 🎨 **Design Responsivo**
- **Desktop**: Layout completo com sidebar
- **Tablet**: Layout adaptativo
- **Mobile**: Interface otimizada para toque

## 🎯 Componentes da Interface

### 📱 **Header**
- Logo animado do agente
- Status da API em tempo real
- Indicador de conectividade

### 🏠 **Hero Section**
- Título principal
- Descrição do serviço
- Cards de status

### 📑 **Abas Principais**
1. **Código**: Editor de texto para Python
2. **Upload**: Interface de upload de arquivos
3. **Exemplos**: Galeria de exemplos

### 📈 **Seção de Resultados**
- Código gerado com syntax highlighting
- Botões de ação (copiar/baixar)
- Informações detalhadas do resultado

## 🔧 Configuração da API

O frontend se conecta automaticamente com a API em:
- **Base URL**: `http://localhost:8000`
- **Endpoints**: Todos os endpoints da API
- **CORS**: Habilitado para desenvolvimento

### 🌐 **Endpoints Utilizados**
```javascript
GET  /status              // Status da API
GET  /exemplos           // Lista de exemplos
POST /gerar-testes       // Código personalizado
POST /upload-arquivo     // Upload de arquivo
POST /processar-exemplo/{nome} // Processar exemplo
```

## 🎨 Customização

### 🎨 **Cores e Temas**
```css
:root {
    --primary-color: #0d6efd;
    --success-color: #198754;
    --warning-color: #ffc107;
    --danger-color: #dc3545;
    --info-color: #0dcaf0;
}
```

### 📱 **Breakpoints Responsivos**
```css
/* Mobile */
@media (max-width: 768px) { ... }

/* Tablet */
@media (min-width: 769px) and (max-width: 1024px) { ... }

/* Desktop */
@media (min-width: 1025px) { ... }
```

## 🚀 Melhorias Futuras

### 🔄 **V2.0 - Recursos Avançados**
- [ ] Editor de código com autocomplete
- [ ] Drag & drop para upload
- [ ] Dark mode toggle
- [ ] PWA (Progressive Web App)
- [ ] Histórico de gerações
- [ ] Compartilhamento de códigos

### 🌐 **V2.1 - Integrações**
- [ ] GitHub integration
- [ ] Export para diferentes formatos
- [ ] Temas personalizáveis
- [ ] Múltiplos idiomas
- [ ] Analytics de uso

### 📊 **V2.2 - Analytics**
- [ ] Dashboard de métricas
- [ ] Relatórios de qualidade
- [ ] Estatísticas de uso
- [ ] Performance metrics

## 🐛 Troubleshooting

### ❌ **API Offline**
- Verificar se o servidor está rodando
- Confirmar porta e URL corretas
- Verificar logs do servidor

### 🚫 **CORS Errors**
- API já configurada com CORS
- Verificar configuração do middleware
- Testar em localhost

### 📱 **Problemas Mobile**
- Interface totalmente responsiva
- Testado em diferentes dispositivos
- Viewport configurado corretamente

## 📞 Suporte

Para problemas ou sugestões:
1. Verificar logs no console do navegador
2. Confirmar status da API
3. Revisar configurações de rede
4. Consultar documentação da API

---

## 🎉 Interface Completa e Funcional!

O frontend está **100% integrado** com a API e oferece uma experiência moderna e intuitiva para geração de testes unitários! 🚀

**Acesse:** http://localhost:8000/app