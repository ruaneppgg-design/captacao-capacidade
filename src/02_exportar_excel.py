"""
02_exportar_excel.py — Gera uma planilha Excel para conferir os resultados da limpeza.

Rodar na raiz do projeto:
    python src/02_exportar_excel.py            # Rondônia (padrão)
    python src/02_exportar_excel.py --uf AC    # outra UF
Saída: outputs/tabelas/conferencia_<UF>.xlsx com 4 abas:
    painel (município × ano), convenios, propostas, emendas
Requisitos: pip install pandas pyarrow openpyxl
"""
import argparse
from pathlib import Path
import pandas as pd

LIMITE_EXCEL = 1_048_575
COD_UF = {"RO": "11", "AC": "12", "AM": "13", "RR": "14", "PA": "15", "AP": "16", "TO": "17", "MA": "21", "PI": "22",
          "CE": "23", "RN": "24", "PB": "25", "PE": "26", "AL": "27", "SE": "28", "BA": "29", "MG": "31", "ES": "32",
          "RJ": "33", "SP": "35", "PR": "41", "SC": "42", "RS": "43", "MS": "50", "MT": "51", "GO": "52", "DF": "53"}

def ler(caminho: Path):
    if caminho.exists():
        return pd.read_parquet(caminho)
    csv = caminho.with_suffix(".csv")
    if csv.exists():
        return pd.read_csv(csv, sep=";", decimal=",", dtype={"cod_ibge": str})
    print(f"[aviso] não encontrado: {caminho.name}")
    return None

def main(raiz: Path, uf: str):
    cod = COD_UF[uf]
    abas = {
        "painel": raiz / "data/processed/painel_municipio_ano.parquet",
        "convenios": raiz / "data/interim/convenios_municipais.parquet",
        "propostas": raiz / "data/interim/propostas_municipais.parquet",
        "emendas": raiz / "data/interim/emendas_municipio_ano.parquet",
    }
    saida = raiz / "outputs/tabelas" / f"conferencia_{uf}.xlsx"
    saida.parent.mkdir(parents=True, exist_ok=True)
    with pd.ExcelWriter(saida, engine="openpyxl") as xw:
        for nome, caminho in abas.items():
            df = ler(caminho)
            if df is None:
                continue
            df = df[df["cod_ibge"].astype(str).str[:2] == cod]
            for c in df.select_dtypes(include=["datetimetz"]).columns:
                df[c] = df[c].dt.tz_localize(None)
            if len(df) > LIMITE_EXCEL:
                print(f"[aviso] {nome}: {len(df):,} linhas, acima do limite do Excel; gravando só as primeiras.")
                df = df.head(LIMITE_EXCEL)
            df.to_excel(xw, sheet_name=nome, index=False)
            ws = xw.sheets[nome]
            ws.freeze_panes = "B2"
            ws.auto_filter.ref = ws.dimensions
            for col in ws.columns:
                largura = max(len(str(col[0].value or "")), *(len(str(c.value or "")) for c in col[1:200])) + 2
                ws.column_dimensions[col[0].column_letter].width = min(largura, 45)
            print(f"[ok] {nome}: {len(df):,} linhas".replace(",", "."))
    print(f"\nPlanilha salva em {saida}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--raiz", default=".")
    ap.add_argument("--uf", default="RO", choices=sorted(COD_UF))
    a = ap.parse_args()
    main(Path(a.raiz), a.uf)
