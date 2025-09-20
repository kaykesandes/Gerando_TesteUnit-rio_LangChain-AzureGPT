#!/usr/bin/env python3
"""
API FastAPI para o Agente Gerador de Testes Unitários.
Esta API permite gerar testes unitários automaticamente usando LangChain + Azure OpenAI.
"""

import os
import sys
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

from fastapi import FastAPI, HTTPException, File, UploadFile, Form
from fastapi.responses import JSONResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import uvicorn

# Adicionar o diretório src ao path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from test_generator_agent import TestGeneratorAgent

# Modelos Pydantic para requisições e respostas
class CodeRequest(BaseModel):
    """Modelo para requisição de geração de testes a partir de código."""
    codigo: str
    nome_modulo: str
    
class TestResponse(BaseModel):
    """Modelo para resposta de geração de testes."""
    sucesso: bool
    mensagem: str
    arquivo_teste: Optional[str] = None
    conteudo_teste: Optional[str] = None
    timestamp: str

class StatusResponse(BaseModel):
    """Modelo para resposta de status da API."""
    status: str
    versao: str
    agente_inicializado: bool
    variaveis_configuradas: bool

# Inicializar aplicação FastAPI
app = FastAPI(
    title="Agente Gerador de Testes Unitários",
    description="API para gerar testes unitários automaticamente usando LangChain + Azure OpenAI",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Servir arquivos estáticos do frontend
app.mount("/static", StaticFiles(directory="frontend"), name="static")

# Variável global para o agente
agent: Optional[TestGeneratorAgent] = None

def verificar_variaveis_ambiente() -> Dict[str, bool]:
    """Verifica se todas as variáveis de ambiente necessárias estão configuradas."""
    required_vars = [
        "AZURE_OPENAI_API_KEY",
        "AZURE_OPENAI_ENDPOINT", 
        "AZURE_OPENAI_API_VERSION",
        "AZURE_OPENAI_DEPLOYMENT_NAME"
    ]
    
    resultado = {}
    for var in required_vars:
        resultado[var] = bool(os.getenv(var))
    
    return resultado

def inicializar_agente() -> bool:
    """Inicializa o agente de geração de testes."""
    global agent
    
    try:
        # Verificar variáveis de ambiente
        vars_env = verificar_variaveis_ambiente()
        if not all(vars_env.values()):
            return False
        
        # Inicializar agente
        agent = TestGeneratorAgent()
        return True
    
    except Exception as e:
        print(f"Erro ao inicializar agente: {e}")
        return False

@app.on_event("startup")
async def startup_event():
    """Evento executado na inicialização da API."""
    print("🚀 Iniciando API do Agente Gerador de Testes...")
    
    # Criar diretórios necessários
    Path("tests").mkdir(exist_ok=True)
    Path("uploads").mkdir(exist_ok=True)
    
    # Tentar inicializar o agente
    if inicializar_agente():
        print("✅ Agente inicializado com sucesso!")
    else:
        print("⚠️ Agente não pôde ser inicializado. Verifique as variáveis de ambiente.")

@app.get("/", response_model=StatusResponse)
async def root():
    """Endpoint raiz que retorna o status da API."""
    vars_env = verificar_variaveis_ambiente()
    
    return StatusResponse(
        status="online",
        versao="1.0.0",
        agente_inicializado=agent is not None,
        variaveis_configuradas=all(vars_env.values()),
        timestamp=datetime.now().isoformat()
    )

@app.get("/app")
async def get_frontend():
    """Serve a interface web do frontend."""
    return FileResponse("frontend/index.html")

@app.get("/status", response_model=StatusResponse)
async def get_status():
    """Endpoint para verificar o status detalhado da API."""
    vars_env = verificar_variaveis_ambiente()
    
    return StatusResponse(
        status="online",
        versao="1.0.0", 
        agente_inicializado=agent is not None,
        variaveis_configuradas=all(vars_env.values()),
        timestamp=datetime.now().isoformat()
    )

@app.post("/gerar-testes", response_model=TestResponse)
async def gerar_testes(request: CodeRequest):
    """
    Gera testes unitários a partir de código Python fornecido.
    
    Args:
        request: Objeto contendo o código Python e nome do módulo
        
    Returns:
        Resposta com o resultado da geração de testes
    """
    if agent is None:
        raise HTTPException(
            status_code=503, 
            detail="Agente não inicializado. Verifique as variáveis de ambiente."
        )
    
    try:
        # Gerar testes
        test_path = agent.process_code_string(
            request.codigo, 
            request.nome_modulo, 
            "tests"
        )
        
        if test_path:
            # Ler conteúdo do arquivo de teste gerado
            with open(test_path, 'r', encoding='utf-8') as f:
                conteudo_teste = f.read()
            
            return TestResponse(
                sucesso=True,
                mensagem="Testes gerados com sucesso!",
                arquivo_teste=test_path,
                conteudo_teste=conteudo_teste,
                timestamp=datetime.now().isoformat()
            )
        else:
            return TestResponse(
                sucesso=False,
                mensagem="Falha ao gerar testes. Verifique o código fornecido.",
                timestamp=datetime.now().isoformat()
            )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro interno ao gerar testes: {str(e)}"
        )

@app.post("/upload-arquivo", response_model=TestResponse)
async def upload_arquivo(
    file: UploadFile = File(...),
    nome_modulo: Optional[str] = Form(None)
):
    """
    Faz upload de um arquivo Python e gera testes para ele.
    
    Args:
        file: Arquivo Python a ser processado
        nome_modulo: Nome opcional para o módulo (se não fornecido, usa o nome do arquivo)
        
    Returns:
        Resposta com o resultado da geração de testes
    """
    if agent is None:
        raise HTTPException(
            status_code=503,
            detail="Agente não inicializado. Verifique as variáveis de ambiente."
        )
    
    # Verificar se é arquivo Python
    if not file.filename.endswith('.py'):
        raise HTTPException(
            status_code=400,
            detail="Apenas arquivos .py são aceitos"
        )
    
    try:
        # Ler conteúdo do arquivo
        conteudo = await file.read()
        codigo = conteudo.decode('utf-8')
        
        # Determinar nome do módulo
        if not nome_modulo:
            nome_modulo = Path(file.filename).stem
        
        # Gerar testes
        test_path = agent.process_code_string(codigo, nome_modulo, "tests")
        
        if test_path:
            # Ler conteúdo do arquivo de teste gerado
            with open(test_path, 'r', encoding='utf-8') as f:
                conteudo_teste = f.read()
            
            return TestResponse(
                sucesso=True,
                mensagem=f"Testes gerados com sucesso para {file.filename}!",
                arquivo_teste=test_path,
                conteudo_teste=conteudo_teste,
                timestamp=datetime.now().isoformat()
            )
        else:
            return TestResponse(
                sucesso=False,
                mensagem="Falha ao gerar testes. Verifique o código do arquivo.",
                timestamp=datetime.now().isoformat()
            )
    
    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="Erro ao decodificar arquivo. Certifique-se de que é um arquivo texto válido."
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro interno ao processar arquivo: {str(e)}"
        )

@app.get("/exemplos")
async def listar_exemplos():
    """Lista os arquivos de exemplo disponíveis."""
    examples_dir = Path("examples")
    
    if not examples_dir.exists():
        return {"exemplos": [], "mensagem": "Diretório de exemplos não encontrado"}
    
    python_files = list(examples_dir.glob("*.py"))
    
    exemplos = []
    for file in python_files:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                # Ler apenas as primeiras linhas para descrição
                lines = f.readlines()[:10]
                descricao = ""
                for line in lines:
                    if line.strip().startswith('"""') or line.strip().startswith("'''"):
                        descricao = line.strip().replace('"""', '').replace("'''", "")
                        break
            
            exemplos.append({
                "nome": file.name,
                "caminho": str(file),
                "descricao": descricao
            })
        except Exception:
            continue
    
    return {"exemplos": exemplos}

@app.post("/processar-exemplo/{nome_exemplo}", response_model=TestResponse)
async def processar_exemplo(nome_exemplo: str):
    """
    Processa um arquivo de exemplo específico e gera testes para ele.
    
    Args:
        nome_exemplo: Nome do arquivo de exemplo (sem extensão .py)
        
    Returns:
        Resposta com o resultado da geração de testes
    """
    if agent is None:
        raise HTTPException(
            status_code=503,
            detail="Agente não inicializado. Verifique as variáveis de ambiente."
        )
    
    # Construir caminho do arquivo
    example_file = Path("examples") / f"{nome_exemplo}.py"
    
    if not example_file.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Arquivo de exemplo '{nome_exemplo}.py' não encontrado"
        )
    
    try:
        # Processar arquivo
        test_path = agent.process_file(str(example_file), "tests")
        
        if test_path:
            # Ler conteúdo do arquivo de teste gerado
            with open(test_path, 'r', encoding='utf-8') as f:
                conteudo_teste = f.read()
            
            return TestResponse(
                sucesso=True,
                mensagem=f"Testes gerados com sucesso para {nome_exemplo}!",
                arquivo_teste=test_path,
                conteudo_teste=conteudo_teste,
                timestamp=datetime.now().isoformat()
            )
        else:
            return TestResponse(
                sucesso=False,
                mensagem=f"Falha ao gerar testes para {nome_exemplo}.",
                timestamp=datetime.now().isoformat()
            )
    
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Erro interno ao processar exemplo: {str(e)}"
        )

@app.get("/download-teste/{nome_arquivo}")
async def download_teste(nome_arquivo: str):
    """
    Faz download de um arquivo de teste gerado.
    
    Args:
        nome_arquivo: Nome do arquivo de teste (sem o prefixo 'test_')
        
    Returns:
        Arquivo de teste para download
    """
    test_file = Path("tests") / f"test_{nome_arquivo}.py"
    
    if not test_file.exists():
        raise HTTPException(
            status_code=404,
            detail=f"Arquivo de teste 'test_{nome_arquivo}.py' não encontrado"
        )
    
    return FileResponse(
        path=str(test_file),
        filename=f"test_{nome_arquivo}.py",
        media_type="text/plain"
    )

if __name__ == "__main__":
    # Configuração para execução direta
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )