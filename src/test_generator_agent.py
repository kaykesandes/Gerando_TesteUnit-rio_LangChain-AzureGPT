"""
Agente Gerador de Testes Unitários
Este módulo implementa um agente de IA que gera automaticamente testes unitários
para código Python usando Azure OpenAI.
"""

import os
import ast
import json
import requests
from pathlib import Path
from typing import List, Dict, Any
from dotenv import load_dotenv

# Carregar variáveis de ambiente
load_dotenv()

class TestGeneratorAgent:
    """
    Agente que gera testes unitários automaticamente para código Python.
    """
    
    def __init__(self):
        """Inicializa o agente com a configuração do Azure OpenAI."""
        
        # Configurar credenciais Azure OpenAI
        self.api_key = os.getenv("AZURE_OPENAI_API_KEY")
        self.endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        self.api_version = os.getenv("AZURE_OPENAI_API_VERSION")
        self.deployment_name = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
        
        # Construir URL da API
        self.api_url = f"{self.endpoint}/openai/deployments/{self.deployment_name}/chat/completions?api-version={self.api_version}"
        
        # Headers para requisições
        self.headers = {
            "Content-Type": "application/json",
            "api-key": self.api_key
        }
        
        # Template do sistema para geração de testes
        self.system_prompt = """
        Você é um especialista em Python e testes unitários. Sua tarefa é analisar código Python 
        e gerar testes unitários abrangentes usando pytest.
        
        REGRAS IMPORTANTES:
        1. SEMPRE comece o arquivo de teste com "import pytest"
        2. Use funções de teste que começam com "test_"
        3. Crie testes para casos de sucesso E casos de falha
        4. Use assertions apropriadas (assert, pytest.raises, etc.)
        5. Inclua testes para valores limite e casos extremos
        6. Mantenha os testes legíveis e bem documentados
        7. Se houver tratamento de exceções, teste essas exceções
        8. Use fixtures quando apropriado
        
        O código de teste deve ser limpo, profissional e seguir as melhores práticas do pytest.
        """
    
    def extract_functions_from_code(self, codigo: str) -> List[Dict[str, Any]]:
        """
        Extrai informações sobre funções do código Python.
        
        Args:
            codigo (str): Código Python como string
            
        Returns:
            List[Dict]: Lista de dicionários com informações das funções
        """
        try:
            tree = ast.parse(codigo)
            funcoes = []
            
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef):
                    funcoes.append({
                        'nome': node.name,
                        'linha': node.lineno,
                        'args': [arg.arg for arg in node.args.args],
                        'docstring': ast.get_docstring(node) or ""
                    })
            
            return funcoes
        except SyntaxError as e:
            print(f"Erro de sintaxe no código: {e}")
            return []
    
    def generate_tests(self, codigo: str) -> str:
        """
        Gera testes unitários para o código fornecido.
        
        Args:
            codigo (str): Código Python para o qual gerar testes
            
        Returns:
            str: Código dos testes unitários gerados
        """
        try:
            # Preparar prompt para o modelo
            user_prompt = f"""
            Analise o seguinte código Python e gere testes unitários completos:

            ```python
            {codigo}
            ```

            Gere um arquivo de teste completo com:
            - Import do pytest
            - Import das funções/classes a serem testadas
            - Testes para casos de sucesso
            - Testes para casos de erro/exceção
            - Testes para valores limite
            
            Retorne APENAS o código Python do arquivo de teste, sem explicações adicionais.
            """
            
            # Preparar payload para requisição
            payload = {
                "messages": [
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "temperature": 0.1,
                "max_tokens": 2000
            }
            
            # Fazer requisição para Azure OpenAI
            response = requests.post(
                self.api_url,
                headers=self.headers,
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"].strip()
            else:
                print(f"Erro na API: {response.status_code} - {response.text}")
                return ""
        
        except Exception as e:
            print(f"Erro ao gerar testes: {e}")
            return ""
    
    def process_file(self, input_file: str, output_dir: str = "tests") -> str:
        """
        Processa um arquivo Python e gera os testes correspondentes.
        
        Args:
            input_file (str): Caminho para o arquivo Python de entrada
            output_dir (str): Diretório onde salvar os testes gerados
            
        Returns:
            str: Caminho do arquivo de teste gerado
        """
        try:
            # Ler o arquivo de entrada
            with open(input_file, 'r', encoding='utf-8') as f:
                codigo = f.read()
            
            # Gerar testes
            print(f"Gerando testes para {input_file}...")
            testes = self.generate_tests(codigo)
            
            if not testes:
                print("Não foi possível gerar testes.")
                return ""
            
            # Determinar nome do arquivo de teste
            input_path = Path(input_file)
            test_filename = f"test_{input_path.stem}.py"
            test_path = Path(output_dir) / test_filename
            
            # Criar diretório se não existir
            test_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Salvar arquivo de teste
            with open(test_path, 'w', encoding='utf-8') as f:
                f.write(testes)
            
            print(f"Testes gerados em: {test_path}")
            return str(test_path)
        
        except Exception as e:
            print(f"Erro ao processar arquivo: {e}")
            return ""
    
    def process_code_string(self, codigo: str, nome_modulo: str, output_dir: str = "tests") -> str:
        """
        Processa uma string de código Python e gera os testes correspondentes.
        
        Args:
            codigo (str): Código Python como string
            nome_modulo (str): Nome do módulo (usado para nomear o arquivo de teste)
            output_dir (str): Diretório onde salvar os testes gerados
            
        Returns:
            str: Caminho do arquivo de teste gerado
        """
        try:
            # Gerar testes
            print(f"Gerando testes para {nome_modulo}...")
            testes = self.generate_tests(codigo)
            
            if not testes:
                print("Não foi possível gerar testes.")
                return ""
            
            # Determinar nome do arquivo de teste
            test_filename = f"test_{nome_modulo}.py"
            test_path = Path(output_dir) / test_filename
            
            # Criar diretório se não existir
            test_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Salvar arquivo de teste
            with open(test_path, 'w', encoding='utf-8') as f:
                f.write(testes)
            
            print(f"Testes gerados em: {test_path}")
            return str(test_path)
        
        except Exception as e:
            print(f"Erro ao processar código: {e}")
            return ""


def main():
    """Função principal para demonstrar o uso do agente."""
    agent = TestGeneratorAgent()
    
    print("=== Agente Gerador de Testes Unitários ===")
    print("Este agente analisa código Python e gera testes unitários automaticamente.")
    print()
    
    # Exemplo de uso
    exemplo_codigo = """
def soma(a, b):
    \"\"\"Soma dois números.\"\"\"
    return a + b

def divisao(a, b):
    \"\"\"Divide dois números.\"\"\"
    if b == 0:
        raise ValueError("Divisão por zero não é permitida")
    return a / b
"""
    
    print("Código de exemplo:")
    print(exemplo_codigo)
    print("\nGerando testes...")
    
    # Gerar testes para o código de exemplo
    test_path = agent.process_code_string(exemplo_codigo, "exemplo", "tests")
    
    if test_path:
        print(f"\nTestes gerados com sucesso em: {test_path}")
        
        # Mostrar conteúdo dos testes gerados
        with open(test_path, 'r', encoding='utf-8') as f:
            print("\nConteúdo dos testes gerados:")
            print("=" * 50)
            print(f.read())
    else:
        print("Falha ao gerar testes.")


if __name__ == "__main__":
    main()