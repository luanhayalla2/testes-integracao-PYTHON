<div align="center">
  <img src="C:\Users\aluno.SENACLAB\.gemini\antigravity\brain\4688511f-1201-413f-bfc4-54383e9191da\integration_tests_banner_1777404551003.png" width="100%" alt="Banner Integration Tests" />

  # 🧪 Testes de Integração com Python & Flask
  
  > Suite de testes automatizados para validação de APIs REST utilizando **Flask**, **Pytest** e **Coverage**.
  
  [![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
  [![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
  [![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org/)
</div>

---

## 📖 Visão Geral

Este módulo faz parte do **Tutorial de Testes de Integração** e foca especificamente na implementação em Python. Aqui, validamos como o micro-framework Flask lida com requisições HTTP e se integra corretamente à nossa camada de dados simulada.

---

## 🚀 Tecnologias e Ferramentas

- **Flask:** Utilizado para expor os endpoints da API de produtos.
- **Pytest:** Framework de testes principal, escolhido pela sua simplicidade e poder.
- **Pytest-cov:** Utilizado para medir a eficácia dos testes através da cobertura de código.

---

## 📁 Estrutura de Arquivos

```text
📂 testes-integracao-PYTHON
 ┣ 📂 src
 ┃ ┣ 📜 app.py            # Definição das rotas e lógica da API
 ┃ ┣ 📜 test_app.py       # Testes unitários e de integração
 ┃ ┗ 📜 produtos.py       # Simulação de banco de dados (In-memory)
 ┗ 📜 README.md           # Documentação do módulo
```

---

## ⚙️ Instalação e Execução

### 1. Preparar o Ambiente
Recomendamos o uso de um ambiente virtual:
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
```

### 2. Instalar Dependências
```bash
pip install flask pytest pytest-cov
```

### 3. Executar Suite de Testes
Para rodar todos os testes com relatório de cobertura no terminal:
```bash
pytest --cov=src --cov-report=term-missing
```

---

## 🛡️ Cenários de Teste

1. **Listagem Completa:** Garante que o endpoint `/produtos` retorna a lista completa de itens.
2. **Busca por ID (Sucesso):** Valida o retorno correto de um produto individual.
3. **Busca por ID (Falha):** Valida o tratamento de erro (404) para IDs inexistentes.
4. **Integridade de Dados:** Verifica se os tipos de dados (JSON) e campos obrigatórios estão presentes.

---

<div align="center">
  <p>Foco em Qualidade e Confiabilidade 🛡️</p>
</div>
