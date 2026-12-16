"""
01_limpar.py — Monta as bases municipais de captação a partir dos arquivos brutos.

Rodar na raiz do projeto (pasta captacao-capacidade):
    python src/01_limpar.py                 # período padrão 2015–2025
    python src/01_limpar.py --ini 2015 --fim 2025

Entradas (data/raw/, como baixadas; .csv solto ou dentro de .zip):
    transferegov_discricionarias/ siconv_proposta.csv, siconv_convenio.csv, siconv_emenda.csv
    transparencia_emendas/        EmendasParlamentares_PorFavorecido.csv
Saídas:
    data/interim/propostas_municipais.parquet     1 linha por proposta de prefeitura
    data/interim/convenios_municipais.parquet     1 linha por convênio de prefeitura
    data/interim/emendas_municipio_ano.parquet    emendas recebidas por prefeituras, por município, ano e tipo
    data/processed/painel_municipio_ano.parquet   painel município × ano (base da análise)
    docs/relatorio_limpeza.md                     diagnóstico: o que entrou, o que saiu e por quê
Valores em R$ NOMINAIS (deflacionar pelo IPCA na etapa seguinte).
Requisitos: pip install pandas pyarrow
"""
import argparse, csv, io, re, sys, unicodedata, zipfile
from pathlib import Path
import pandas as pd

# ---------------- leitura ----------------
def localizar(raw: Path, nome: str):
    """Acha o arquivo pelo nome em data/raw (solto ou dentro de zip). Devolve função que abre o stream."""
    for p in raw.rglob("*"):
        if p.is_file() and p.name.lower() == nome.lower():
            return lambda p=p: open(p, "rb")
    for z in raw.rglob("*.zip"):
        with zipfile.ZipFile(z) as zf:
            for n in zf.namelist():
                if Path(n).name.lower() == nome.lower():
                    return lambda z=z, n=n: zipfile.ZipFile(z).open(n)
    return None

def detectar(abrir):
    with abrir() as f:
        amostra = f.read(200_000)
    corte = amostra.rfind(b"\n")
    amostra = amostra[:corte] if corte > 0 else amostra
    for enc in ("utf-8-sig", "latin-1"):
        try:
            texto = amostra.decode(enc); break
        except UnicodeDecodeError:
            continue
    try:
        sep = csv.Sniffer().sniff(texto.splitlines()[0], delimiters=";,|\t").delimiter
    except csv.Error:
        sep = ";"
    return enc, sep

def ler(raw, nome, colunas, obrigatorio=True):
    abrir = localizar(raw, nome)
    if abrir is None:
        if obrigatorio:
            sys.exit(f"Arquivo não encontrado em data/raw: {nome}")
        return None
    enc, sep = detectar(abrir)
    with abrir() as f:
        df = pd.read_csv(io.TextIOWrapper(f, encoding=enc, errors="replace"), sep=sep, dtype=str,
                         usecols=lambda c: c.strip() in colunas, keep_default_na=False, na_values=[""])
    df.columns = [c.strip() for c in df.columns]
    faltando = set(colunas) - set(df.columns)
    if faltando:
        sys.exit(f"{nome}: colunas não encontradas {sorted(faltando)}. Rode o inventário de novo e confira os nomes.")
    LOG.append(f"- `{nome}`: {fmt(len(df))} linhas lidas (codificação {enc}, separador {sep!r})")
    return df

# ---------------- limpeza ----------------
def num(s: pd.Series) -> pd.Series:
    """Converte '1.234,56', '1234,56' ou '1234.56' em número."""
    s = s.fillna("").astype(str).str.strip().str.replace("R$", "", regex=False).str.replace(" ", "", regex=False)
    tem_virgula = s.str.contains(",", regex=False)
    s = s.where(~tem_virgula, s.str.replace(".", "", regex=False).str.replace(",", ".", regex=False))
    return pd.to_numeric(s, errors="coerce")

def data(s: pd.Series) -> pd.Series:
    iso = s.fillna("").str.match(r"^\d{4}-\d{2}-\d{2}")
    out = pd.to_datetime(s.where(~iso), format="%d/%m/%Y", errors="coerce")
    out = out.fillna(pd.to_datetime(s.where(iso).str[:10], format="%Y-%m-%d", errors="coerce"))
    return out

def ibge7(s: pd.Series) -> pd.Series:
    return s.fillna("").astype(str).str.replace(r"\D", "", regex=True).replace("", pd.NA)

def sem_acento(s: pd.Series) -> pd.Series:
    return s.fillna("").map(lambda x: unicodedata.normalize("NFKD", x).encode("ascii", "ignore").decode().upper().strip())

def contagem(s: pd.Series, n=15) -> str:
    vc = s.fillna("(vazio)").value_counts().head(n)
    return "\n".join(f"  - {k}: {fmt(v)}" for k, v in vc.items())

LOG = []

def fmt(n) -> str:
    """Número no padrão brasileiro: 1.234.567"""
    return f"{float(n):,.0f}".replace(",", ".")

def salvar(df: pd.DataFrame, caminho: Path):
    """Grava em parquet; sem pyarrow instalado, grava CSV (separador ;, decimal ,) para abrir no Excel."""
    try:
        df.to_parquet(caminho, index=False)
    except ImportError:
        caminho = caminho.with_suffix(".csv")
        df.to_csv(caminho, index=False, sep=";", decimal=",", encoding="utf-8-sig")
        LOG.append(f"- (pyarrow não instalado: salvo como {caminho.name})")
    return caminho

def main(raiz: Path, ini: int, fim: int):
    raw = raiz / "data/raw"
    (raiz / "data/interim").mkdir(parents=True, exist_ok=True)
    (raiz / "data/processed").mkdir(parents=True, exist_ok=True)
    LOG.append(f"# Relatório de limpeza\n\nPeríodo: {ini}–{fim}. Valores em R$ nominais.\n\n## Arquivos lidos")

    # 1. Propostas de prefeituras
    prop = ler(raw, "siconv_proposta.csv", ["ID_PROPOSTA", "UF_PROPONENTE", "MUNIC_PROPONENTE", "COD_MUNIC_IBGE",
               "NATUREZA_JURIDICA", "ANO_PROP", "MODALIDADE", "SIT_PROPOSTA", "DESC_ORGAO_SUP",
               "VL_GLOBAL_PROP", "VL_REPASSE_PROP", "VL_CONTRAPARTIDA_PROP"])
    LOG.append("\n## Naturezas jurídicas encontradas nas propostas\n" + contagem(prop["NATUREZA_JURIDICA"]))
    prop_todas = prop[["MUNIC_PROPONENTE", "UF_PROPONENTE", "COD_MUNIC_IBGE"]].copy()
    nat = sem_acento(prop["NATUREZA_JURIDICA"])
    municipal = nat.str.contains("MUNICIPAL") & ~nat.str.contains("CONSORCIO")
    prop = prop[municipal].copy()
    prop["cod_ibge"] = ibge7(prop["COD_MUNIC_IBGE"])
    prop["ano_proposta"] = pd.to_numeric(prop["ANO_PROP"], errors="coerce").astype("Int64")
    for c in ("VL_GLOBAL_PROP", "VL_REPASSE_PROP", "VL_CONTRAPARTIDA_PROP"):
        prop[c.lower()] = num(prop[c])
    tam = prop["cod_ibge"].str.len().value_counts(dropna=False)
    LOG.append(f"\n## Propostas de prefeituras\n- Filtro: natureza jurídica contém \"MUNICIPAL\" (consórcios excluídos): {fmt(len(prop))} propostas")
    LOG.append("- Tamanho do código IBGE (o esperado é 7 dígitos):\n" + "\n".join(f"  - {k}: {fmt(v)}" for k, v in tam.items()))
    if (prop["cod_ibge"].str.len() == 6).any():
        LOG.append("  - ATENÇÃO: há códigos com 6 dígitos (sem o dígito verificador). Será preciso cruzar com a tabela de municípios do IBGE.")
    LOG.append("- Situações das propostas:\n" + contagem(prop["SIT_PROPOSTA"]))

    # 2. Emendas vinculadas às propostas (Transferegov)
    em = ler(raw, "siconv_emenda.csv", ["ID_PROPOSTA", "NR_EMENDA", "IND_IMPOSITIVO", "TIPO_PARLAMENTAR", "VALOR_REPASSE_EMENDA"])
    em["valor_repasse_emenda"] = num(em["VALOR_REPASSE_EMENDA"])
    em["impositivo"] = sem_acento(em["IND_IMPOSITIVO"]).isin(["SIM", "S", "1", "TRUE"])
    em_prop = em.groupby("ID_PROPOSTA").agg(n_emendas=("NR_EMENDA", "nunique"),
                                            emenda_impositiva=("impositivo", "max"),
                                            valor_emendas=("valor_repasse_emenda", "sum")).reset_index()
    LOG.append("\n## Emendas vinculadas a propostas (Transferegov)\n- Valores de IND_IMPOSITIVO:\n" + contagem(em["IND_IMPOSITIVO"]) +
               "\n- Valores de TIPO_PARLAMENTAR:\n" + contagem(em["TIPO_PARLAMENTAR"]))

    # 3. Convênios
    conv = ler(raw, "siconv_convenio.csv", ["NR_CONVENIO", "ID_PROPOSTA", "ANO", "DIA_ASSIN_CONV", "SIT_CONVENIO",
               "VL_GLOBAL_CONV", "VL_REPASSE_CONV", "VL_CONTRAPARTIDA_CONV", "VL_DESEMBOLSADO_CONV", "VL_SALDO_CONTA"])
    conv["data_assinatura"] = data(conv["DIA_ASSIN_CONV"])
    conv["ano"] = conv["data_assinatura"].dt.year.astype("Int64")
    sem_data = conv["ano"].isna()
    conv.loc[sem_data, "ano"] = pd.to_numeric(conv.loc[sem_data, "ANO"], errors="coerce").astype("Int64")
    LOG.append(f"\n## Convênios\n- Sem data de assinatura legível (usado o campo ANO): {fmt(sem_data.sum())}")
    for c in ("VL_GLOBAL_CONV", "VL_REPASSE_CONV", "VL_CONTRAPARTIDA_CONV", "VL_DESEMBOLSADO_CONV", "VL_SALDO_CONTA"):
        conv[c.lower()] = num(conv[c])
    antes = len(conv)
    conv = conv.merge(prop[["ID_PROPOSTA", "cod_ibge", "UF_PROPONENTE", "MUNIC_PROPONENTE", "MODALIDADE", "DESC_ORGAO_SUP", "ano_proposta"]],
                      on="ID_PROPOSTA", how="inner")
    conv = conv.merge(em_prop, on="ID_PROPOSTA", how="left")
    conv["n_emendas"] = conv["n_emendas"].fillna(0).astype(int)
    conv["emenda_impositiva"] = conv["emenda_impositiva"].astype("boolean").fillna(False)
    conv["origem"] = "Voluntária (sem emenda)"
    conv.loc[conv["n_emendas"] > 0, "origem"] = "Emenda via convênio"
    # Termo de compromisso = PAC/Novo PAC (transferência obrigatória da Lei 11.578/2007), não convênio voluntário
    conv.loc[sem_acento(conv["MODALIDADE"]).str.contains("TERMO DE COMPROMISSO"), "origem"] = "PAC (termo de compromisso)"
    sit = sem_acento(conv["SIT_CONVENIO"])
    conv["valido"] = ~(sit.str.contains("ANULAD") | sit.str.contains("RESCINDID") | sit.str.contains("CANCELAD"))
    ids_todos_convenios = set(conv["ID_PROPOSTA"].unique())   # antes do filtro de período
    conv["valor_emendas"] = conv["valor_emendas"].fillna(0)
    conv = conv[conv["ano"].between(ini, fim)]
    LOG.append(f"- Convênios no arquivo: {fmt(antes)}; de prefeituras no período {ini}–{fim}: {fmt(len(conv))}")
    LOG.append("- Por origem:\n" + contagem(conv["origem"]) + "\n- Por instrumento (MODALIDADE):\n" + contagem(conv["MODALIDADE"]))
    LOG.append("- Situações:\n" + contagem(conv["SIT_CONVENIO"]))
    inval = conv[~conv["valido"]]
    LOG.append(f"- Anulados, rescindidos ou cancelados (fora das somas de repasse): {fmt(len(inval))} convênios, R$ {fmt(inval['vl_repasse_conv'].sum())}")

    # 4. Taxa de aprovação: proposta virou convênio?
    prop["virou_convenio"] = prop["ID_PROPOSTA"].isin(ids_todos_convenios)
    sp = sem_acento(prop["SIT_PROPOSTA"])
    prop["enviada"] = ~sp.str.contains("CADASTRAD")
    prop["pendente"] = ~prop["virou_convenio"] & (sp.str.contains("ANALISE") | sp.str.contains("COMPLEMENTA")) & prop["enviada"]
    prop = prop[prop["ano_proposta"].between(ini, fim)]

    # 5. Emendas do Portal da Transparência — POR FAVORECIDO (quem efetivamente recebeu o dinheiro)
    #    O arquivo por localidade subestima muito o que chega às prefeituras: emendas Pix e fundo a fundo
    #    costumam estar registradas com localidade estadual ou nacional.
    fav = ler(raw, "EmendasParlamentares_PorFavorecido.csv", ["Código da Emenda", "Tipo de Emenda", "Ano/Mês", "Favorecido",
              "Natureza Jurídica", "UF Favorecido", "Município Favorecido", "Valor Recebido"], obrigatorio=False)
    if fav is not None:
        LOG.append("\n## Emendas recebidas por prefeituras (Portal da Transparência, por favorecido)")
        LOG.append("- Naturezas jurídicas dos favorecidos:\n" + contagem(fav["Natureza Jurídica"], 25))
        LOG.append("- Tipos de emenda:\n" + contagem(fav["Tipo de Emenda"]))
        natf = sem_acento(fav["Natureza Jurídica"])
        fav = fav[natf.str.contains("MUNICIP") & ~natf.str.contains("CONSORCIO")].copy()
        fav["valor"] = num(fav["Valor Recebido"])
        fav["ano"] = pd.to_numeric(fav["Ano/Mês"].str.extract(r"((?:19|20)\d{2})")[0], errors="coerce").astype("Int64")
        # nome do município + UF -> código IBGE, usando o próprio arquivo de propostas
        chave = lambda m, u: sem_acento(m).str.replace(r"[^A-Z ]", " ", regex=True).str.split().str.join(" ") + "|" + sem_acento(u)
        mapa = prop_todas.dropna(subset=["COD_MUNIC_IBGE"]).assign(k=lambda d: chave(d["MUNIC_PROPONENTE"], d["UF_PROPONENTE"]))
        mapa = mapa.groupby("k")["COD_MUNIC_IBGE"].agg(lambda x: x.mode().iat[0])
        fav["cod_ibge"] = ibge7(chave(fav["Município Favorecido"], fav["UF Favorecido"]).map(mapa))
        sem = fav["cod_ibge"].isna()
        LOG.append(f"- Pagamentos a órgãos municipais: {fmt(len(fav))}; sem código IBGE encontrado pelo nome: {fmt(sem.sum())} (R$ {fmt(fav.loc[sem, 'valor'].sum())})")
        if sem.any():
            LOG.append("- Municípios não encontrados (conferir grafia):\n" + contagem(fav.loc[sem, "Município Favorecido"] + "/" + fav.loc[sem, "UF Favorecido"], 15))
        fav = fav[~sem & fav["ano"].between(ini, fim)]
        tipo = sem_acento(fav["Tipo de Emenda"])
        fav["tipo"] = "outras"
        fav.loc[tipo.str.contains("ESPECIA"), "tipo"] = "individual_especial"
        fav.loc[tipo.str.contains("INDIVIDUAL") & ~tipo.str.contains("ESPECIA"), "tipo"] = "individual_finalidade"
        fav.loc[tipo.str.contains("BANCADA"), "tipo"] = "bancada"
        fav.loc[tipo.str.contains("COMISS"), "tipo"] = "comissao"
        fav.loc[tipo.str.contains("RELATOR"), "tipo"] = "relator"
        em_mun = fav.groupby(["cod_ibge", "ano", "tipo"], as_index=False)["valor"].sum().rename(columns={"valor": "recebido"})
        salvar(em_mun, raiz / "data/interim/emendas_municipio_ano.parquet")
        LOG.append("- Classificação usada (confira com a lista de tipos acima):\n" + contagem(fav["tipo"]))
    else:
        em_mun = None
        LOG.append("\n## Emendas\n- EmendasParlamentares_PorFavorecido.csv não encontrado: painel sai sem emendas.")

    # 6. Salvar bases intermediárias
    cols_prop = ["ID_PROPOSTA", "cod_ibge", "UF_PROPONENTE", "MUNIC_PROPONENTE", "ano_proposta", "MODALIDADE", "SIT_PROPOSTA",
                 "DESC_ORGAO_SUP", "vl_global_prop", "vl_repasse_prop", "vl_contrapartida_prop", "enviada", "pendente", "virou_convenio"]
    salvar(prop[cols_prop], raiz / "data/interim/propostas_municipais.parquet")
    cols_conv = ["NR_CONVENIO", "ID_PROPOSTA", "cod_ibge", "UF_PROPONENTE", "MUNIC_PROPONENTE", "ano", "data_assinatura", "MODALIDADE",
                 "DESC_ORGAO_SUP", "origem", "n_emendas", "emenda_impositiva", "SIT_CONVENIO", "valido", "vl_global_conv", "vl_repasse_conv",
                 "vl_contrapartida_conv", "vl_desembolsado_conv", "vl_saldo_conta", "valor_emendas"]
    salvar(conv[cols_conv], raiz / "data/interim/convenios_municipais.parquet")

    # 7. Painel município × ano
    env = prop[prop["enviada"]]
    p = env.groupby(["cod_ibge", "ano_proposta"]).agg(n_propostas=("ID_PROPOSTA", "nunique"),
                                                       n_propostas_aprovadas=("virou_convenio", "sum"),
                                                       n_propostas_pendentes=("pendente", "sum")).reset_index().rename(columns={"ano_proposta": "ano"})
    p["taxa_aprovacao"] = p["n_propostas_aprovadas"] / p["n_propostas"]  # anos recentes: há propostas ainda em análise
    validos = conv[conv["valido"]]
    nomes = {"Voluntária (sem emenda)": "repasse_voluntario", "Emenda via convênio": "repasse_emenda_convenio", "PAC (termo de compromisso)": "repasse_pac"}
    c = validos.pivot_table(index=["cod_ibge", "ano"], columns="origem", values="vl_repasse_conv", aggfunc="sum", fill_value=0)
    c.columns = [nomes[x] for x in c.columns]
    c = c.reset_index()
    c = c.merge(validos.groupby(["cod_ibge", "ano"]).agg(n_convenios=("NR_CONVENIO", "nunique"),
                                                         desembolsado=("vl_desembolsado_conv", "sum")).reset_index(), on=["cod_ibge", "ano"], how="outer")
    c = c.merge(conv[~conv["valido"]].groupby(["cod_ibge", "ano"]).agg(n_convenios_anulados=("NR_CONVENIO", "nunique")).reset_index(),
                on=["cod_ibge", "ano"], how="outer")
    painel = p.merge(c, on=["cod_ibge", "ano"], how="outer")
    if em_mun is not None:
        e = em_mun.pivot_table(index=["cod_ibge", "ano"], columns="tipo", values="recebido", aggfunc="sum", fill_value=0)
        e.columns = ["emenda_recebida_" + x for x in e.columns]
        painel = painel.merge(e.reset_index(), on=["cod_ibge", "ano"], how="outer")
    num_cols = [x for x in painel.columns if x not in ("cod_ibge", "ano", "taxa_aprovacao")]
    painel[num_cols] = painel[num_cols].fillna(0)
    painel["uf_cod"] = painel["cod_ibge"].str[:2]
    painel = painel.sort_values(["cod_ibge", "ano"])
    salvar(painel, raiz / "data/processed/painel_municipio_ano.parquet")
    ro = painel[painel["uf_cod"] == "11"]
    LOG.append(f"\n## Painel município × ano\n- {fmt(painel['cod_ibge'].nunique())} municípios, {fmt(len(painel))} linhas")
    LOG.append(f"- Rondônia (código 11): {ro['cod_ibge'].nunique()} municípios de 52 esperados")
    LOG.append("- Colunas: " + ", ".join(painel.columns))
    LOG.append("\n## Próximos passos\n1. Conferir as listas de naturezas jurídicas e de tipos de emenda acima.\n"
               "2. Deflacionar pelo IPCA e dividir pela população (valores per capita).\n3. Juntar a capacidade técnica (MUNIC).")
    (raiz / "docs/relatorio_limpeza.md").write_text("\n".join(LOG), encoding="utf-8")
    print("\n".join(LOG))

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--raiz", default=".", help="pasta do projeto (padrão: pasta atual)")
    ap.add_argument("--ini", type=int, default=2015)
    ap.add_argument("--fim", type=int, default=2025)
    a = ap.parse_args()
    main(Path(a.raiz), a.ini, a.fim)
