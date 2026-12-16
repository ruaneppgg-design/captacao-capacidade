# CLAUDE.md — contexto do projeto para o assistente

## O que é este projeto
Dissertação do MPGPP (FGV EAESP, ênfase em Governos Subnacionais e Cidades) de Ruan Aranha, especialista em políticas públicas na Sepog/RO.

**Pergunta:** a emenda Pix (transferência especial, EC 105/2019) reduziu o peso da capacidade técnica do município na captação de recursos federais? A exigência de plano de trabalho a partir de 2025 trouxe esse peso de volta?

- H1: a diferença de captação entre municípios de alta e baixa capacidade diminuiu depois de 2020.
- H2: a diferença voltou a crescer a partir de 2025.
- H3: o efeito é maior em municípios pequenos e no Norte e Nordeste.

**Desenho:** painel município × ano, 2015–2025, Brasil inteiro, com Rondônia como caso aprofundado. Diferenças em diferenças com intensidade (capacidade medida em 2015–2019) e estudo de eventos. Comparação principal: emenda Pix × emenda via convênio. PAC só como teste de robustez.

O texto completo está em `docs/dossie.md`. As decisões já tomadas estão em `docs/decisoes.md`: respeite-as e não as mude sem perguntar.

## Estrutura
- `setup_projeto.py` — cria as pastas (`criar`) e lista arquivos e colunas baixados (`inventario`).
- `src/01_limpar.py` — monta propostas, convênios, emendas e o painel município × ano.
- `src/02_exportar_excel.py` — exporta uma UF para Excel, para conferência sem código.
- `docs/` — dossiê, dicionário de variáveis, fontes, decisões, relatórios.
- `data/` — dados (fora do Git). `data/raw/` é imutável: nunca editar nem apagar.

## Regras de trabalho (obrigatórias)
1. **Explicar antes de mudar.** Antes de criar ou alterar código, explique em português simples, em até 5 linhas: o que vai mudar, por quê, e o que conferir no resultado. Espere a confirmação.
2. **Uma mudança por vez**, pequena, e testável. Nada de reescrever arquivos inteiros sem pedido.
3. **Toda decisão sobre dados ou método** vira uma linha em `docs/decisoes.md`.
4. **Nunca usar dados internos do Governo de RO** (extratos de empenho, QDD, CRE, sistemas estaduais). Só dados públicos.
5. **Ambiente Windows / PowerShell.** Rode sempre com `.\.venv\Scripts\python.exe`, não com `python`.
6. **Conferir números contra a fonte oficial** quando um resultado mudar: os 52 municípios de Rondônia e os totais do relatório de limpeza são a referência.
7. Linguagem simples nas explicações: o autor está aprendendo a programar e precisa saber defender cada passo na banca.
