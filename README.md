# 📊 DS Python com Planilhas

Bem-vindo! 🚀  
Este repositório contém exemplos, scripts e notebooks para realizar análise de dados e automação usando Python com planilhas (Excel/Google Sheets). O foco é facilitar workflows de Data Science integrando manipulação de dados, visualizações e exportação para planilhas.

---

## ✨ O que tem aqui
- 🧾 Notebooks com estudos de caso e demonstrações
- 🛠️ Scripts para leitura/escrita de planilhas (pandas, openpyxl, gspread)
- 📈 Exemplos de visualizações e transformações de dados
- 🔁 Pipelines simples para importação, limpeza e exportação

---

## 🔧 Tecnologias e libs comuns
- Python 3.8+
- pandas
- openpyxl
- gspread (para Google Sheets)
- matplotlib / seaborn
- Jupyter Notebook / JupyterLab

(Adicione/atualize o arquivo requirements.txt conforme necessário)

---

## 🧭 Estrutura sugerida do repositório
- data/                 → arquivos de entrada (CSV, XLSX)
- notebooks/            → Jupyter Notebooks com análises
- scripts/              → scripts .py para tarefas automatizadas
- utils/                → funções utilitárias para manipulação de planilhas
- outputs/              → resultados exportados (relatórios, planilhas geradas)

---

## ⚙️ Como usar (exemplos rápidos)

1. Clone o repositório:
```bash
git clone https://github.com/leandroFilipy/DS-python-com-planilhas.git
cd DS-python-com-planilhas
```

2. Crie e ative um ambiente virtual:
```bash
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows (PowerShell)
.venv\Scripts\Activate.ps1
```

3. Instale dependências:
```bash
pip install -r requirements.txt
```

4. Rode um notebook:
```bash
jupyter lab
# ou
jupyter notebook
```

5. Executar script de exemplo:
```bash
python scripts/processa_planilha.py --input data/exemplo.xlsx --output outputs/resultado.xlsx
```

---

## 💡 Boas práticas e dicas
- Mantenha dados sensíveis fora do repositório (use .gitignore e variáveis de ambiente).
- Para Google Sheets, use credenciais de serviço e não commitá-las.
- Documente transformações de dados nos notebooks (combinação de código + explicação).
- Versione requisitos (requirements.txt) para reproducibilidade.

---

## 🤝 Contribuições
Contribuições são bem-vindas! 🎉  
- Abra uma issue descrevendo a ideia/bug.
- Faça um fork, crie uma branch com o seu PR (feature/bugfix), e envie o pull request.
- Siga o padrão de commits e escreva uma descrição clara das mudanças.

---

## 🧾 Licença
Este projeto pode usar a licença MIT (ou a que você preferir). Atualize conforme necessário.

---

## 📬 Contato
- GitHub: @leandroFilipy  
Se quiser ajuda com um caso específico, abra uma issue com detalhes (ex.: versão do Python, amostra de dados e objetivo).

---

Feito com ❤️ e planilhas 🧑‍💻📑
