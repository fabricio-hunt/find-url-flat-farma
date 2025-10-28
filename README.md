
# Projeto: Geração de URLs de Produtos Bemol Farma

## 📘 Descrição
Este script em Python automatiza a geração de URLs padronizadas para produtos da Bemol Farma.  
Ele lê uma base principal com códigos e descrições de produtos, filtra os códigos desejados (listados em um arquivo .txt) e cria URLs limpas, no formato:

https://www.bemolfarma.com.br/{nome-do-produto-tratado}/p

---

## 📂 Estrutura de Pastas

bemol_farma_urls/
│
├── data/
│   ├── base_principal.xls      ← planilha com colunas "_CodigoReferenciaProduto" e "_LinkTexto (Não alterável)"
│   ├── codigos.txt             ← lista de códigos a serem buscados (um por linha)
│
├── output/
│   ├── base_resultado.xlsx     ← resultado final com URLs geradas
│   ├── nao_encontrados.txt     ← lista de códigos do TXT não encontrados na base
│
└── main.py                     ← script principal em Python

---

## ⚙️ Dependências

Antes de rodar, instale as bibliotecas necessárias:
```
pip install pandas xlrd openpyxl
```

---

## ▶️ Como Executar

1. Abra o VS Code na pasta do projeto.
2. Confirme que `data/base_principal.xls` e `data/codigos.txt` estão no diretório correto.
3. No terminal, execute:
```
python main.py
```
4. O script exibirá um diagnóstico no terminal e salvará os resultados em `/output`.

---

## 🧠 O que o script faz

1. Lê a base principal (Excel `.xls` ou `.xlsx` automaticamente);
2. Lê o arquivo `codigos.txt` e filtra os produtos correspondentes;
3. Gera a coluna `URL_Final` padronizada:
   - Remove acentos e caracteres especiais;
   - Converte para letras minúsculas;
   - Substitui espaços e símbolos por hífens;
   - Remove hífens duplicados;
   - Gera o link completo no formato:
     ```
     https://www.bemolfarma.com.br/{texto-tratado}/p
     ```
4. Gera relatório com:
   - Quantidade de códigos encontrados e não encontrados;
   - Arquivo `nao_encontrados.txt` com os códigos ausentes;
   - Planilha `base_resultado.xlsx` com colunas:
     `_CodigoReferenciaProduto`, `_LinkTexto (Não alterável)` e `URL_Final`.

---

## 💡 Exemplo de URL gerada

| Nome Original                          | URL Final |
|----------------------------------------|-----------|
| Álcool Gel 70% Spray 200ML             | https://www.bemolfarma.com.br/alcool-gel-70-spray-200ml/p |
| Repelente XO Inseto 15% Frasco 100ML   | https://www.bemolfarma.com.br/repelente-xo-inseto-15-frasco-100ml/p |
| Bepantol Baby Cx/100G                  | https://www.bemolfarma.com.br/bepantol-baby-cx-100g/p |

---

## 🧾 Saídas

Após a execução, serão criados os arquivos:

- `output/base_resultado.xlsx` → Base filtrada com URLs.
- `output/nao_encontrados.txt` → Lista dos códigos não encontrados.

---

## 🧰 Tecnologias

- **Python 3.13+**
- **Pandas**
- **OpenPyXL**
- **XLrd**

---

## ✍️ Autor
Desenvolvido por Fabricio Baraúna  
GitHub: [seu-usuario-aqui]
