# Dicionário de variáveis

Fonte dos nomes: `docs/inventario_colunas.csv` (13/10/2026). Revisado em 13/10/2026 após a conferência de Rondônia. Script que gera as variáveis: `src/01_limpar.py`.

## Painel município × ano (`data/processed/painel_municipio_ano.parquet`)

| Variável final | Arquivo de origem | Coluna(s) original(is) | Tipo | Descrição | Observações |
|---|---|---|---|---|---|
| cod_ibge | siconv_proposta | COD_MUNIC_IBGE | texto (7) | Município proponente ou de aplicação | O convênio não tem código IBGE: vem da proposta (ID_PROPOSTA). Nas emendas, vem do nome do município + UF |
| ano | siconv_convenio / siconv_proposta / PorFavorecido | DIA_ASSIN_CONV (ano) / ANO_PROP / Ano/Mês do recebimento | inteiro | Ano de assinatura (convênio), de envio (proposta) ou da emenda | Sem data de assinatura legível, usa o campo ANO |
| n_propostas | siconv_proposta | ID_PROPOSTA | inteiro | Propostas enviadas pela prefeitura no ano | Filtro: NATUREZA_JURIDICA contém "Municipal", sem consórcios; exclui as só "Cadastradas" (nunca enviadas) |
| n_propostas_pendentes | siconv_proposta | SIT_PROPOSTA | inteiro | Propostas ainda em análise ou complementação | Anos recentes: a taxa de aprovação ainda vai subir |
| n_propostas_aprovadas | siconv_proposta + siconv_convenio | ID_PROPOSTA | inteiro | Propostas do ano que viraram convênio (em qualquer ano) | |
| taxa_aprovacao | calculada | — | proporção | n_propostas_aprovadas ÷ n_propostas | Candidata a indicador de capacidade técnica |
| repasse_voluntario | siconv_convenio | VL_REPASSE_CONV | R$ nominal | Repasse federal em convênios e contratos de repasse sem emenda | Só convênios válidos (sem anulados, rescindidos ou cancelados) |
| repasse_pac | siconv_convenio + siconv_proposta | VL_REPASSE_CONV, MODALIDADE | R$ nominal | Termos de compromisso (PAC / Novo PAC) | Transferência obrigatória (Lei 11.578/2007), separada das voluntárias |
| repasse_emenda_convenio | siconv_convenio + siconv_emenda | VL_REPASSE_CONV | R$ nominal | Repasse federal em convênios com emenda vinculada | Vínculo pela proposta (ID_PROPOSTA) |
| n_convenios | siconv_convenio | NR_CONVENIO | inteiro | Convênios válidos assinados no ano | |
| n_convenios_anulados | siconv_convenio | SIT_CONVENIO | inteiro | Convênios anulados, rescindidos ou cancelados | Outro indicador de (falta de) capacidade |
| desembolsado | siconv_convenio | VL_DESEMBOLSADO_CONV | R$ nominal | Valor já desembolsado dos convênios do ano | Mede execução, não captação |
| emenda_recebida_individual_especial | EmendasParlamentares_PorFavorecido | Valor Recebido, Tipo de Emenda | R$ nominal | Emendas individuais via transferência especial (emenda Pix) recebidas pela prefeitura | Favorecido com natureza jurídica municipal; município pelo nome + UF |
| emenda_recebida_individual_finalidade | idem | idem | R$ nominal | Emendas individuais com finalidade definida | Inclui fundo municipal de saúde |
| emenda_recebida_bancada | idem | idem | R$ nominal | Emendas de bancada | |
| emenda_recebida_comissao | idem | idem | R$ nominal | Emendas de comissão | |
| emenda_recebida_relator | idem | idem | R$ nominal | Emendas de relator (RP9) | Existem até 2022 |
| uf_cod | calculada | cod_ibge (2 primeiros dígitos) | texto (2) | Código da UF | Rondônia = 11 |

## Variáveis ainda não construídas

| Variável | Fonte | Semana |
|---|---|---|
| Valores reais (deflacionados) | IPCA (IBGE) | 2 |
| Valores per capita | Estimativas populacionais (IBGE) | 2 |
| Capacidade técnica: servidores de nível superior por mil hab. | MUNIC/IBGE | 2 |
| Alinhamento partidário prefeito × presidente | TSE | 3 |

## Colunas úteis que ficaram de fora (para depois)

- `siconv_convenio`: VL_CONTRAPARTIDA_CONV, VL_SALDO_CONTA, DIA_FIM_VIGENC_CONV → risco de devolução (painel P5 · Transferências e captação).
- `siconv_emenda`: NOME_PARLAMENTAR, IND_IMPOSITIVO → emendas por parlamentar.
- `EmendasParlamentares_PorFavorecido`: Natureza Jurídica, Tipo Favorecido → quem recebe de fato (fundo municipal × prefeitura).
- `siconv_desembolso`: DATA_DESEMBOLSO → tempo entre assinatura e primeiro desembolso (outro indicador de capacidade).
