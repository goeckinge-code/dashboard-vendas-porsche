"""Prepara a base do desafio para a dashboard.

Uso: python ferramentas/preparar_base.py planilha_original.xlsx
Gera dados/vendas_tratadas.csv e atualiza os dados embutidos no index.html.
"""
import json
import re
import sys
from pathlib import Path

import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
FAMILIAS = ["911", "718", "Taycan", "Panamera", "Macan", "Cayenne"]
SITUACAO = {"Delivered": "Entregue", "Cancelled": "Cancelada"}  # o resto fica "Em andamento"

bruta = pd.read_excel(sys.argv[1], dtype=str)

# Só as colunas sanitizadas. Nome do cliente e do vendedor ficam de fora.
base = pd.DataFrame({
    "id": bruta["sale_id"].astype(int),
    "data": bruta["SaleDateSanitized"].where(bruta["SaleDateSanitized"] != "INVALID", ""),
    "modelo": bruta["PorscheModelSanitized"],
    "familia": bruta["PorscheModelSanitized"].str.split().str[0],
    "ano_modelo": bruta["ModelYearSanitized"].astype(int),
    "preco_usd": bruta["SalesPriceSanitized"].astype(float),
    "pagamento": bruta["PayMethodSanitized"],
    "cidade": bruta["CitySanitized"],
    "estado": bruta["StateSanitized"],
    "status": bruta["DeliveryStatusSanitized"],
})
base["situacao"] = base["status"].map(SITUACAO).fillna("Em andamento")

assert base["id"].is_unique and len(base) == 100
assert set(base["familia"]) == set(FAMILIAS)
assert base["preco_usd"].gt(0).all()

base.to_csv(RAIZ / "dados" / "vendas_tratadas.csv", index=False)

pagina = RAIZ / "index.html"
if pagina.exists():
    linhas = json.dumps(base.values.tolist(), ensure_ascii=False, separators=(",", ":"))
    texto = re.sub(r"/\*DADOS\*/.*?/\*FIM\*/", lambda _: f"/*DADOS*/{linhas}/*FIM*/",
                   pagina.read_text(encoding="utf-8"), flags=re.S)
    pagina.write_text(texto, encoding="utf-8")

print(f"{len(base)} vendas, {(base['data'] == '').sum()} sem data válida")
