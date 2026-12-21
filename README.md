Contexto do Projeto:

Encurtador de URLs (estilo Bit.ly) em Python para aprender na prática habilidades em Engenharia de Software.





O foco inicial é rodar no terminal (sem API por enquanto) usando Hash Map, Set e Base62 (Estruturas de Dados), arquitetura em camadas (Clean Code), Pytest (Testes), Git (branches e commits) e depois evoluir para Docker + GitHub Actions (CI/CD).





\# 🔗 Encurtador de URLs (URL Shortener API)



Encurtador de URLs desenvolvido com \*\*FastAPI\*\*, \*\*SQLite\*\* e interface web responsiva em HTML/CSS/JavaScript. O sistema gera códigos curtos usando codificação \*\*Base62\*\*, exibe o histórico de links e contabiliza os cliques de cada acesso.



\## ✨ Funcionalidades



\- \*\*Encurtamento de URLs (`POST /shorten`)\*\* com geração de código curto em \*\*Base62\*\*.

\- \*\*Redirecionamento automático (`GET /{code}`)\*\* com incremento no contador de cliques.

\- \*\*Histórico de links (`GET /urls`)\*\* com URL curta, URL original e total de cliques.

\- \*\*Exclusão de links (`DELETE /urls/{code}`)\*\* via API ou interface web.

\- \*\*Interface web integrada (`/`)\*\* com formulário, truncamento de URLs longas, botão de copiar, botão de excluir e atualização automática de cliques.

\- \*\*Persistência em SQLite (`urls.db`)\*\* com criação/migração automática da coluna `clicks`.

\- \*\*Testes automatizados\*\* com `unittest` e `TestClient`.



\## 🛠️ Tecnologias



\- Python 3.12+

\- FastAPI

\- Uvicorn

\- SQLite (`sqlite3`)

\- Pydantic

\- `unittest` / `httpx` (`TestClient`)



\## 📁 Estrutura do projeto



```text

url-shortener/

├── src/

│   ├── api.py          # Rotas da API e interface web (HTML/CSS/JS)

│   ├── storage.py      # Operações no banco SQLite (urls.db)

│   ├── encoder.py      # ID inteiro -> Base62

│   └── decoder.py      # Base62 -> ID inteiro

├── tests/

│   ├── test\_api.py

│   ├── test\_storage.py

│   ├── test\_encoder.py

│   └── test\_decoder.py

├── urls.db             # Banco SQLite (gerado automaticamente)

└── README.md









🚀 Passo a passo para executar



1\. Clonar o repositório:

git clone <URL\_DO\_SEU\_REPOSITORIO>

cd url-shortener





2\. Criar e ativar o ambiente virtual

Windows (PowerShell):



PowerShell

python -m venv .venv

.\\.venv\\Scripts\\Activate.ps1



Linux / macOS:

python3 -m venv .venv

source .venv/bin/activate





3\. Instalar as dependências

Bash



pip install fastapi uvicorn httpx







4\. Iniciar o servidor

Bash



python -m uvicorn src.api:app --reload





5\. Acessar a aplicação



&#x20;   Interface web: http://127.0.0.1:8000



&#x20;   Documentação interativa (Swagger): http://127.0.0.1:8000/docs





6\. Rodar os testes automatizados

Bash



python -m unittest discover -s tests -v

