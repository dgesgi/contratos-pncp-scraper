# Coletor de contratos do PNCP

Este projeto contém um script Python chamado `contratos_pncp_scraper.py` que extrai dados de contratos a partir de um link de determinado edital no Portal Nacional de Contratações Públicas (PNCP). O link é obtido observando as chamadas de rede (network) no DevTools do navegador ao avançar páginas do edital.

## ⚙️ Requisitos

- Python 3.8 ou superior
- Acesso à internet
- Permissões para instalar pacotes via `pip`

## 📦 Instalação

1. **Clone o projeto:**
   ```bash
   git clone https://github.com/dgesgi/contratos-pncp-scraper.git
   cd contratos-pncp-scraper
   ```

2. **Crie um ambiente virtual:**

   ```bash
   python -m venv venv
   ```

3. **Ative o ambiente virtual:**
- No Linux:

   ```bash
   python -m venv venv
   ```
- No Windows:

   ```bash
   venv\Scripts\activate
   ```
4. **Instale as dependências:**

   ```bash
   pip install -r requirements.txt
   ```

## 🔗 Atualização do Link do Edital
1. Abra o arquivo `contratos_pncp_scraper.py` em um editor de texto.
2. Localize a variável que contém o link do edital (geralmente uma URL usada para requisições).
3. Substitua pelo link desejado, obtido via DevTools ao navegar pelas páginas do edital no PNCP.

## 🚀 Execução
Com o ambiente virtual ativado e o link atualizado:

   ```bash
   python contratos_pncp_scraperp.py
   ```
Após a execução será criado o arquivo `contratos.xlsx`