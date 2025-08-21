# ☕ Projeto de Limpeza de Dados - Dataset de Vendas de Café  
![GitHub last commit](https://img.shields.io/github/last-commit/seu-usuario/seu-repositorio)
![Streamlit](https://img.shields.io/badge/Streamlit-v1.30-orange)
![Python](https://img.shields.io/badge/Python-3.12-blue)  

---

## 🎯 Objetivo do Projeto
Este projeto tem como objetivo **limpar e padronizar um dataset de vendas de uma loja de café**, facilitando a análise e visualização de dados.  

O projeto utiliza **Streamlit** para criar uma interface interativa, permitindo que qualquer usuário execute as etapas de limpeza sem necessidade de codificação.

---

## 🗂 Estrutura do Projeto

```
├─ app.py                  # Aplicativo Streamlit principal  
├─ dirty_cafe_sales.csv    # Dataset original  
├─ requirements.txt        # Dependências Python  
└─ README.md               # Este arquivo
```

---

## ⚡ Funcionalidades
O projeto realiza as seguintes etapas de limpeza de dados:

| Etapa | Descrição |
|-------|-----------|
| 1️⃣ Padronizar colunas de texto | Ajusta maiúsculas/minúsculas, remove espaços extras. |
| 2️⃣ Converter datas | Converte a coluna 'Transaction Date' para datetime. |
| 3️⃣ Padronizar números | Converte colunas numéricas corretamente. |
| 4️⃣ Tratar valores ausentes | Preenche valores NaN com "Não Informado". |
| 5️⃣ Remover duplicatas | Remove linhas duplicadas do dataset. |
| 6️⃣ Remover linhas com erros | Exclui linhas com valores "Error" ou "Nan". |
| 7️⃣ Substituir "unknown" | Substitui valores "unknown" por "Desconhecido". |

💡 **Dica visual:** A interface Streamlit mostra uma **barra de progresso** indicando o avanço das etapas e libera o download do dataset limpo somente após a conclusão de todas as etapas.

---

## 🛠 Tecnologias Utilizadas
- Python 3.12  
- Streamlit  
- Pandas  

---

## 🚀 Como Executar Localmente

1. Clone este repositório:  
```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

2. Crie um ambiente virtual e instale as dependências:
```bash
python -m venv venv
# Linux/macOS
source venv/bin/activate
# Windows
venv\Scripts\activate
pip install -r requirements.txt
```

3. Execute o Streamlit:
```bash
streamlit run app.py
```

---

## 🌐 Versão Online
O app está hospedado no **Streamlit Cloud**, você pode acessar diretamente através do link:  
💻 [Abrir App](https://data-cleaning-e-preprocessing-de-vendas-de-cafe-34dse96b4ihv3x.streamlit.app)


## 📫 Contato
Desenvolvido por **Murilo Rodrigues**
- GitHub: https://github.com/murilorodri-co
- LinkedIn: [in/murilo-rodrigues-8153292b9](https://www.linkedin.com/in/murilo-rodrigues-8153292b9)
