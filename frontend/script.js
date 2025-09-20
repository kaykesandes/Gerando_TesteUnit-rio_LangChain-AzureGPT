// Frontend JavaScript for Test Generator
class TestGeneratorApp {
    constructor() {
        this.apiBaseUrl = 'http://localhost:8000';
        this.currentTestContent = '';
        this.currentFileName = '';
        
        this.init();
    }

    init() {
        this.checkApiStatus();
        this.setupEventListeners();
        this.loadExamples();
        
        // Check API status every 30 seconds
        setInterval(() => this.checkApiStatus(), 30000);
    }

    setupEventListeners() {
        // Code form submission
        document.getElementById('code-form').addEventListener('submit', (e) => {
            e.preventDefault();
            this.generateTestsFromCode();
        });

        // Upload form submission
        document.getElementById('upload-form').addEventListener('submit', (e) => {
            e.preventDefault();
            this.uploadFile();
        });

        // Copy button
        document.getElementById('copy-btn').addEventListener('click', () => {
            this.copyToClipboard();
        });

        // Download button
        document.getElementById('download-btn').addEventListener('click', () => {
            this.downloadTests();
        });

        // File input change
        document.getElementById('file-input').addEventListener('change', (e) => {
            if (e.target.files.length > 0) {
                const fileName = e.target.files[0].name;
                const moduleName = fileName.replace('.py', '');
                document.getElementById('upload-module-name').value = moduleName;
            }
        });
    }

    async checkApiStatus() {
        try {
            const response = await fetch(`${this.apiBaseUrl}/status`);
            const data = await response.json();
            
            this.updateStatusIndicators(data);
            this.updateNavbarStatus(true);
            
        } catch (error) {
            console.error('Error checking API status:', error);
            this.updateNavbarStatus(false);
            this.updateStatusIndicators({
                status: 'offline',
                agente_inicializado: false,
                variaveis_configuradas: false
            });
        }
    }

    updateNavbarStatus(isOnline) {
        const statusElement = document.getElementById('api-status');
        if (isOnline) {
            statusElement.innerHTML = '<i class="fas fa-circle text-success"></i> Online';
        } else {
            statusElement.innerHTML = '<i class="fas fa-circle text-danger"></i> Offline';
        }
    }

    updateStatusIndicators(data) {
        // API Status
        const statusBadge = document.getElementById('status-badge');
        if (data.status === 'online') {
            statusBadge.className = 'badge bg-success';
            statusBadge.textContent = 'Online';
        } else {
            statusBadge.className = 'badge bg-danger';
            statusBadge.textContent = 'Offline';
        }

        // Agent Status
        const agentBadge = document.getElementById('agent-badge');
        if (data.agente_inicializado) {
            agentBadge.className = 'badge bg-success';
            agentBadge.textContent = 'Ativo';
        } else {
            agentBadge.className = 'badge bg-danger';
            agentBadge.textContent = 'Inativo';
        }

        // Config Status
        const configBadge = document.getElementById('config-badge');
        if (data.variaveis_configuradas) {
            configBadge.className = 'badge bg-success';
            configBadge.textContent = 'Configurado';
        } else {
            configBadge.className = 'badge bg-warning';
            configBadge.textContent = 'Pendente';
        }
    }

    async loadExamples() {
        try {
            const response = await fetch(`${this.apiBaseUrl}/exemplos`);
            const data = await response.json();
            
            this.displayExamples(data.exemplos || []);
            
        } catch (error) {
            console.error('Error loading examples:', error);
            this.displayExamples([]);
        }
    }

    displayExamples(examples) {
        const container = document.getElementById('examples-list');
        
        if (examples.length === 0) {
            container.innerHTML = `
                <div class="col-12 text-center">
                    <div class="alert alert-info">
                        <i class="fas fa-info-circle me-2"></i>
                        Nenhum exemplo disponível. Verifique se a API está rodando.
                    </div>
                </div>
            `;
            return;
        }

        container.innerHTML = examples.map(example => `
            <div class="col-md-6 mb-3">
                <div class="card example-card h-100" data-example="${example.nome.replace('.py', '')}">
                    <div class="card-body">
                        <h6 class="card-title">
                            <i class="fas fa-file-code text-primary me-2"></i>
                            ${example.nome}
                        </h6>
                        <p class="card-text text-muted">
                            ${example.descricao || 'Exemplo de código Python'}
                        </p>
                        <button class="btn btn-outline-primary btn-sm process-example" 
                                data-example="${example.nome.replace('.py', '')}">
                            <i class="fas fa-play me-2"></i>
                            Processar Exemplo
                        </button>
                    </div>
                </div>
            </div>
        `).join('');

        // Add event listeners to example buttons
        document.querySelectorAll('.process-example').forEach(btn => {
            btn.addEventListener('click', (e) => {
                const exampleName = e.target.dataset.example;
                this.processExample(exampleName);
            });
        });
    }

    async generateTestsFromCode() {
        const moduleName = document.getElementById('module-name').value;
        const code = document.getElementById('python-code').value;

        if (!moduleName || !code) {
            this.showToast('Por favor, preencha todos os campos', 'warning');
            return;
        }

        this.showLoading();
        this.hideResults();

        try {
            const response = await fetch(`${this.apiBaseUrl}/gerar-testes`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    codigo: code,
                    nome_modulo: moduleName
                })
            });

            const data = await response.json();
            
            if (data.sucesso) {
                this.displayResults(data);
                this.showToast('Testes gerados com sucesso!', 'success');
            } else {
                this.displayError(data.mensagem);
                this.showToast('Erro ao gerar testes', 'danger');
            }

        } catch (error) {
            console.error('Error generating tests:', error);
            this.displayError('Erro de conexão com a API');
            this.showToast('Erro de conexão', 'danger');
        } finally {
            this.hideLoading();
        }
    }

    async uploadFile() {
        const fileInput = document.getElementById('file-input');
        const moduleName = document.getElementById('upload-module-name').value;

        if (!fileInput.files.length) {
            this.showToast('Por favor, selecione um arquivo', 'warning');
            return;
        }

        this.showLoading();
        this.hideResults();

        const formData = new FormData();
        formData.append('file', fileInput.files[0]);
        if (moduleName) {
            formData.append('nome_modulo', moduleName);
        }

        try {
            const response = await fetch(`${this.apiBaseUrl}/upload-arquivo`, {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            
            if (data.sucesso) {
                this.displayResults(data);
                this.showToast('Arquivo processado com sucesso!', 'success');
            } else {
                this.displayError(data.mensagem);
                this.showToast('Erro ao processar arquivo', 'danger');
            }

        } catch (error) {
            console.error('Error uploading file:', error);
            this.displayError('Erro de conexão com a API');
            this.showToast('Erro de conexão', 'danger');
        } finally {
            this.hideLoading();
        }
    }

    async processExample(exampleName) {
        this.showLoading();
        this.hideResults();

        try {
            const response = await fetch(`${this.apiBaseUrl}/processar-exemplo/${exampleName}`, {
                method: 'POST'
            });

            const data = await response.json();
            
            if (data.sucesso) {
                this.displayResults(data);
                this.showToast(`Exemplo ${exampleName} processado com sucesso!`, 'success');
            } else {
                this.displayError(data.mensagem);
                this.showToast('Erro ao processar exemplo', 'danger');
            }

        } catch (error) {
            console.error('Error processing example:', error);
            this.displayError('Erro de conexão com a API');
            this.showToast('Erro de conexão', 'danger');
        } finally {
            this.hideLoading();
        }
    }

    displayResults(data) {
        document.getElementById('result-message').textContent = data.mensagem;
        document.getElementById('result-details').textContent = 
            `Arquivo: ${data.arquivo_teste} | ${data.timestamp}`;
        
        const codeElement = document.getElementById('generated-tests');
        codeElement.textContent = data.conteudo_teste;
        
        // Store for download/copy
        this.currentTestContent = data.conteudo_teste;
        this.currentFileName = data.arquivo_teste ? 
            data.arquivo_teste.split('/').pop() : 'test_generated.py';

        // Highlight code
        Prism.highlightElement(codeElement);
        
        document.getElementById('results-section').style.display = 'block';
        document.getElementById('error-section').style.display = 'none';
    }

    displayError(message, details = '') {
        document.getElementById('error-message').textContent = message;
        document.getElementById('error-details').textContent = details;
        
        document.getElementById('error-section').style.display = 'block';
        document.getElementById('results-section').style.display = 'none';
    }

    showLoading() {
        document.getElementById('loading').style.display = 'block';
    }

    hideLoading() {
        document.getElementById('loading').style.display = 'none';
    }

    hideResults() {
        document.getElementById('results-section').style.display = 'none';
        document.getElementById('error-section').style.display = 'none';
    }

    copyToClipboard() {
        if (!this.currentTestContent) {
            this.showToast('Nenhum conteúdo para copiar', 'warning');
            return;
        }

        navigator.clipboard.writeText(this.currentTestContent).then(() => {
            this.showToast('Código copiado para a área de transferência!', 'success');
        }).catch(err => {
            console.error('Error copying to clipboard:', err);
            this.showToast('Erro ao copiar código', 'danger');
        });
    }

    downloadTests() {
        if (!this.currentTestContent) {
            this.showToast('Nenhum conteúdo para baixar', 'warning');
            return;
        }

        const blob = new Blob([this.currentTestContent], { type: 'text/plain' });
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = this.currentFileName;
        document.body.appendChild(a);
        a.click();
        document.body.removeChild(a);
        window.URL.revokeObjectURL(url);

        this.showToast('Arquivo baixado com sucesso!', 'success');
    }

    showToast(message, type = 'info') {
        const toast = document.getElementById('toast');
        const toastBody = document.getElementById('toast-message');
        const toastIcon = toast.querySelector('.toast-header i');
        
        // Update content
        toastBody.textContent = message;
        
        // Update icon and color based on type
        const iconClasses = {
            'success': 'fas fa-check-circle text-success',
            'danger': 'fas fa-exclamation-circle text-danger',
            'warning': 'fas fa-exclamation-triangle text-warning',
            'info': 'fas fa-info-circle text-primary'
        };
        
        toastIcon.className = iconClasses[type] || iconClasses.info;
        
        // Show toast
        const bsToast = new bootstrap.Toast(toast);
        bsToast.show();
    }
}

// Initialize app when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new TestGeneratorApp();
});

// Service Worker for offline support (optional)
if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
        navigator.serviceWorker.register('/sw.js')
            .then(registration => {
                console.log('SW registered: ', registration);
            })
            .catch(registrationError => {
                console.log('SW registration failed: ', registrationError);
            });
    });
}