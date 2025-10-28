import pandas as pd
import unicodedata
import re
import os

# === 1. Caminhos ===
base_path = "data/base_principal.xls"
codigos_path = "data/codigos.txt"
output_path = "output/base_resultado.xlsx"

# === 2. Ler planilha principal (detecta .xls ou .xlsx) ===
ext = os.path.splitext(base_path)[1].lower()
if ext == ".xls":
    df = pd.read_excel(base_path, engine="xlrd")
else:
    df = pd.read_excel(base_path, engine="openpyxl")

# Normaliza o nome das colunas (remove espaços extras)
df.columns = df.columns.str.strip()

# === 3. Verifica se as colunas obrigatórias existem ===
colunas_necessarias = ["_CodigoReferenciaProduto", "_LinkTexto (Não alterável)"]
for c in colunas_necessarias:
    if c not in df.columns:
        raise KeyError(f"❌ Coluna obrigatória não encontrada na planilha: {c}")

# === 4. Ler lista de códigos do arquivo txt ===
with open(codigos_path, "r", encoding="utf-8") as f:
    codigos = [linha.strip() for linha in f if linha.strip()]

# Normaliza códigos como strings
df["_CodigoReferenciaProduto"] = df["_CodigoReferenciaProduto"].astype(str).str.strip()

# === 5. Filtrar apenas os códigos desejados ===
df_filtrado = df[df["_CodigoReferenciaProduto"].isin(codigos)].copy()

# === 6. Função de tratamento da URL ===
def gerar_url(texto):
    if pd.isna(texto):
        return None

    # Remove acentos
    texto = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode("utf-8")

    # Converte para minúsculo
    texto = texto.lower()

    # Substitui tudo que não for letra, número ou hífen por hífen
    texto = re.sub(r"[^a-z0-9]+", "-", texto)

    # Remove hífens duplicados e nas extremidades
    texto = re.sub(r"-+", "-", texto).strip("-")

    # Monta URL final
    return f"https://www.bemolfarma.com.br/{texto}/p"

# === 7. Gerar a URL final ===
df_filtrado.loc[:, "URL_Final"] = df_filtrado["_LinkTexto (Não alterável)"].apply(gerar_url)

# === 8. Diagnóstico e relatório de não encontrados ===
total_txt = len(codigos)
total_base = len(df)
total_encontrados = len(df_filtrado)

print("\n📊 Diagnóstico:")
print(f" - Códigos no TXT: {total_txt}")
print(f" - Linhas na base: {total_base}")
print(f" - Códigos encontrados: {total_encontrados}")
print(f" - Códigos não encontrados: {total_txt - total_encontrados}")

nao_encontrados = [c for c in codigos if c not in df_filtrado["_CodigoReferenciaProduto"].tolist()]
os.makedirs("output", exist_ok=True)
with open("output/nao_encontrados.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(nao_encontrados))

print("🧾 Arquivo 'output/nao_encontrados.txt' criado com os códigos faltantes.")

# === 9. Salvar o resultado ===
df_filtrado.to_excel(output_path, index=False, engine="openpyxl")

print(f"\n✅ Processamento concluído! Resultado salvo em: {output_path}")
