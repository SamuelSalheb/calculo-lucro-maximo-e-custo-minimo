# 🏨 Otimização de Lucro para Hotel Corporativo

## 📄 Descrição

Este projeto implementa um **protótipo full stack** para otimização de lucro em um hotel corporativo, inspirado no artigo:

**"Modelagem Econométrica da Demanda de um Meio de Hospedagem em Angra dos Reis Aplicada à Maximização de Lucro da Firma"**  

🔗 [Link do artigo](https://repositorio.fgv.br/items/9344437d-b9c4-4b86-8cbf-38fee5262f79)

O sistema permite:

- 💰 **Maximizar o lucro diário** do hotel considerando custos fixos e variáveis.  
- 📉 **Minimizar o custo total operacional** quando a demanda é baixa.  
- ⚖️ Testar diferentes combinações de **preço e quantidade de quartos corporativos**.  
- 🗄️ Registrar os resultados em um banco de dados SQLite (`resultados.db`).  

O protótipo utiliza **Python (FastAPI)** no back-end e **HTML/JavaScript** no front-end, proporcionando uma interface simples para entrada de dados e visualização de resultados.

---

## ⚙️ Requisitos

- **Python 3.10** ou superior  
- Navegador moderno (Chrome, Edge, Firefox)  
- Bibliotecas Python:
  - `fastapi`
  - `uvicorn`
  - `pydantic`
  - `sympy`
  - `sqlite3` (já incluso no Python padrão)  
- Conexão local para rodar o protótipo (`localhost`)  

Instalação das bibliotecas via pip:

```bash
pip install fastapi uvicorn pydantic sympy

🛠️ Tutorial de instalação e execução

Clonar o repositório

git clone <URL_DO_REPOSITORIO>
cd nome-do-projeto


Inicializar o banco de dados

python db_init.py


Isso cria o arquivo resultados.db com a tabela resultados.

Rodar o back-end

uvicorn app:app --reload


O FastAPI ficará disponível em: http://127.0.0.1:8000

Abrir o front-end

Abra o arquivo index.html no navegador

Insira os parâmetros:

a → parâmetro da função preço-demanda

b → coeficiente da função preço-demanda

F → custo fixo

c → custo variável por quarto

Qmax → capacidade máxima de quartos corporativos

Clique em:

Maximizar Lucro → calcula Q_ótima, Preço ótimo, Lucro e Classificação

Minimizar Custo → calcula Custo mínimo e Classificação

📁 Estrutura de arquivos
.
├── app.py             # Back-end FastAPI
├── db_init.py         # Inicializa o banco SQLite
├── index.html         # Front-end HTML/JavaScript
├── resultados.db      # Banco de dados SQLite (criado após db_init.py)
├── app.log            # Log das operações realizadas
└── README.md          # Este arquivo

🗄️ Banco de dados resultados.db

Tabela: resultados

Colunas:

Coluna	Tipo
id	INTEGER PRIMARY KEY AUTOINCREMENT
a	REAL
b	REAL
F	REAL
c	REAL
Qmax	REAL
Q_otima	REAL
P_otimo	REAL
lucro	REAL
timestamp	TEXT
💻 Exemplos de uso
Maximizar lucro

Entrada:

a = 5226
b = 0.886
F = 40000
c = 42
Qmax = 100


Saída:

Quantidade ótima: 100
Preço ótimo: 5137.4
Lucro ótimo: 469540
Classificação: máximo

Minimizar custo

Entrada:

a = 5226
b = 0.886
F = 40000
c = 42
Qmax = 100


Saída:

Quantidade usada: 0
Custo total mínimo: 40000
Classificação: mínimo

📝 Licença

Este projeto é distribuído sob a licença MIT, permitindo uso, cópia, modificação e distribuição, desde que a atribuição seja mantida.