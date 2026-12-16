# Dissertação — dossiê para conversa com orientadores

Ruan Aranha · MPGPP / FGV EAESP · versão de 16/12/2026

Legenda: **[Certeza]** = dado ou documento verificado · **[Provável]** = dedução forte · **[A fazer]** = ainda não existe.

---

## 1. Em uma frase

A emenda Pix (transferência especial, EC 105/2019) reduziu a desigualdade de captação de recursos federais entre municípios com alta e baixa capacidade técnica? E a exigência de plano de trabalho a partir de 2025 trouxe essa desigualdade de volta?

## 2. Por que o tema importa

- **Volume.** [Certeza] As transferências especiais passaram de cerca de R$ 621 milhões em 2020 (6,6% das emendas individuais) para R$ 7,7 bilhões em 2024 (30,7%), segundo Araujo, Sousa Junior e Santos Junior (preprint SciELO, 2026).
- **Desigualdade de capacidade.** Para captar um convênio, o município precisa apresentar proposta, projeto e prestação de contas. A emenda Pix dispensa projeto e convênio. Logo, ela pode ter mudado *quem* consegue receber recursos.
- **Controle.** [Certeza] Em 2025, o STF passou a exigir plano de trabalho prévio para toda emenda Pix. Em julho de 2026, uma auditoria do TCU em 100 transferências especiais (R$ 198 milhões, 74 entes) encontrou dinheiro em contas não específicas, irregularidades financeiras e falhas de execução. O STF mandou a Polícia Federal apurar e exigiu que estados e municípios identifiquem as emendas nas leis orçamentárias a partir de 2027.
- **O dilema de política pública.** [Provável] O que tornou a emenda Pix mais acessível a municípios fracos (dispensar projeto) é o mesmo que enfraqueceu o controle. A dissertação mede um lado desse dilema, o acesso, e discute o outro.

## 3. Pergunta e hipóteses

**Pergunta principal:** a chegada da emenda Pix reduziu o peso da capacidade técnica do município no volume de recursos federais que ele recebe?

- **H1.** Antes de 2020, municípios com mais capacidade técnica captavam mais emendas e convênios por habitante. Depois de 2020, essa diferença diminuiu, porque a emenda Pix não exige projeto.
- **H2.** A partir de 2025, com a exigência de plano de trabalho, a diferença voltou a crescer.
- **H3 (secundária).** O efeito é mais forte nos municípios pequenos e nas regiões Norte e Nordeste.

## 4. O que já se sabe (e onde está a lacuna)

| Trabalho | O que mostra | O que não faz |
|---|---|---|
| Soares e Melo (2016), *RAP* | Fatores políticos e técnicos explicam as transferências voluntárias | É anterior à emenda Pix |
| Brollo e Nannicini (2012), *APSR* | Alinhamento partidário com o governo federal aumenta transferências | Não trata de capacidade técnica |
| Gomide e Pires (orgs., Ipea, 2014) | Conceito de capacidades estatais | É referencial teórico |
| **Viotti e Brasil (2026), Menção Honrosa no 14º Prêmio SOF** | Com 5.244 emendas pagas a municípios (2015–2025) e o índice i-GeM: na Pix, a capacidade quase não importa (alta capacidade recebe 1,4 vez mais); no fundo a fundo, recebe mais de 4 vezes mais | Compara municípios entre si (correlação); não mede o antes e o depois dentro do mesmo município nem o choque de 2025 |
| Araujo et al. (2026, preprint SciELO) | Distribuição das transferências especiais por partido e região, 2020–2024 | Não tem dados municipais nem capacidade |

**A lacuna que esta dissertação ocupa:**
1. Medir o **antes e o depois** dentro de cada município (painel), e não só comparar municípios.
2. Testar o **segundo choque** (plano de trabalho, 2025), que ninguém avaliou ainda.
3. Medir capacidade também pelo **comportamento** do município (taxa de aprovação de propostas), além de cadastros como a MUNIC.
4. Usar **Rondônia como caso aprofundado**, inclusive com a emenda Pix estadual (Lei estadual 5.809/2024), que não encontrei estudada.

## 5. Desenho da pesquisa

- **Unidade:** município × ano, 2015–2025.
- **Abrangência:** [Provável] todos os municípios do Brasil para a estimação (52 municípios de Rondônia são poucos para inferência), com Rondônia como estudo de caso.
- **Variável de resultado:** recursos federais recebidos por habitante, separados por tipo: convênio voluntário, emenda via convênio, emenda Pix, emenda com finalidade definida, emenda de bancada e PAC.
- **Comparação principal:** emenda Pix × emenda via convênio (mesma origem, o parlamentar; a diferença é exigir ou não projeto). PAC só como teste de robustez.
- **Capacidade técnica (medida antes de 2020, para não ser contaminada pelo próprio resultado):**
  - taxa de aprovação de propostas no Transferegov, 2015–2019;
  - servidores de nível superior por mil habitantes (MUNIC/IBGE);
  - i-GeM, como checagem.
- **Método, em linguagem simples (diferenças em diferenças com intensidade):** a emenda Pix chegou para todos ao mesmo tempo. O que muda de um município para outro é a capacidade. Compara-se a *diferença* entre municípios de alta e baixa capacidade antes de 2020 com a mesma diferença depois de 2020. Se a diferença encolheu, há indício de H1. Repete-se com o corte de 2025 para H2. Um estudo de eventos (gráfico ano a ano) mostra se as tendências eram parecidas antes do choque.
- **Controles:** população, PIB per capita, alinhamento partidário do prefeito com o presidente (TSE).

### Ameaças ao desenho (e como lidar)

| Ameaça | Por que preocupa | Como lidar |
|---|---|---|
| Pandemia em 2020 | Transferências extraordinárias no mesmo ano da emenda Pix | Excluir 2020 ou tratá-lo à parte; separar recursos ligados à Covid |
| Emendas de relator (2020–2022) | Outro canal mudou no mesmo período | Analisar com e sem elas |
| Troca de governo em 2023 | Alinhamento partidário mudou | Controle por alinhamento e efeitos de ano |
| Capacidade pode ser consequência da captação | Quem capta mais contrata mais técnicos | Medir capacidade só no período anterior (2015–2019) e mantê-la fixa |
| Valores de natureza diferente | Convênio = valor pactuado; Pix = valor recebido | Usar valores pagos ou desembolsados para todos os tipos |

## 6. Dados: o que já existe

[Certeza] Base montada e conferida para Rondônia:
- Transferegov: propostas, convênios, emendas e desembolsos (o código do município vem da proposta, ligada ao convênio pelo número da proposta).
- Portal da Transparência: emendas por favorecido, com prefeituras e fundos municipais identificados pelo nome e UF.
- Correções feitas: convênios anulados fora das somas; PAC separado das transferências voluntárias; propostas nunca enviadas fora da taxa de aprovação.

[A fazer] Rodar para o Brasil inteiro; trazer população (IBGE), inflação (IPCA), MUNIC e TSE.

## 7. Resultados preliminares (Rondônia, valores nominais, sem divisão pela população)

- [Certeza] **A emenda Pix substituiu a emenda via convênio.** Era zero até 2019. Em 2023, chegou a R$ 243 milhões e passou a emenda via convênio (R$ 212 milhões). Em 2025: Pix R$ 183 milhões, via convênio R$ 90 milhões.
- [Certeza] **A emenda Pix é o recurso mais bem distribuído (2021–2025):**

| Tipo | Total | Municípios que receberam (de 52) | Gini |
|---|---|---|---|
| Emenda Pix | R$ 699 mi | 52 | 0,34 |
| Emenda com finalidade definida | R$ 491 mi | 52 | 0,41 |
| Emenda via convênio | R$ 769 mi | 52 | 0,53 |
| Voluntária (sem emenda) | R$ 244 mi | 40 | 0,71 |
| PAC | R$ 475 mi | 27 | 0,81 |
| Emenda de bancada | R$ 282 mi | 46 | 0,84 |

- [Certeza] A taxa de aprovação de propostas (2015–2019) vai de 18% a 93% entre os municípios; mediana de 42%.
- [Provável] Municípios que aprovam menos propostas dependem mais da Pix (correlação de Spearman −0,32).
- [Certeza] 154 convênios anulados ou rescindidos entre 2015 e 2025 (8% do total, R$ 166 milhões), em 49 dos 52 municípios.

Limite: é descrição, não prova de causa. Os números mudam com correção pela inflação e divisão pela população.

## 8. Produto técnico (exigência do mestrado profissional)

Proposta para o Governo de Rondônia:
1. Recomendações para apoiar municípios de baixa capacidade a cumprir as novas regras da emenda Pix (plano de trabalho, conta específica, prestação de contas).
2. Desenho de avaliação da Sala dos Municípios prevista no plano de governo 2027–2030, com linha de base de 2026 e implantação escalonada por região.
3. Comparação entre a emenda Pix federal e a estadual (Lei 5.809/2024), com os dados que a própria Sepog publica.

## 9. Perguntas que um orientador provavelmente fará

| Pergunta | Resposta curta |
|---|---|
| "Isso já não foi feito pelo Viotti e Brasil?" | Eles comparam municípios num mesmo período. Eu comparo o mesmo município antes e depois, e testo o choque de 2025. Uso o trabalho deles como ponto de partida. |
| "Qual é o seu tratamento, se a Pix chegou para todos?" | A intensidade: a capacidade técnica medida antes de 2020. O efeito aparece como mudança na diferença entre alta e baixa capacidade. |
| "Como você evita que a capacidade seja efeito da captação?" | Medindo a capacidade só entre 2015 e 2019 e mantendo-a fixa. |
| "Por que só Rondônia?" | Não é só Rondônia: a estimação é nacional; Rondônia é o caso aprofundado e o destino do produto técnico. |
| "E a pandemia?" | 2020 sai da janela principal ou é tratado à parte; há teste de robustez. |
| "Você consegue rodar isso?" | A base já está montada e conferida para Rondônia; falta escalar para o Brasil e estimar com orientação. |
| "Qual a utilidade prática?" | O governo estadual está criando a Sala dos Municípios; a dissertação diz quais municípios mais precisam de apoio e entrega o desenho para avaliá-la. |

## 10. Pitch de 60 segundos

> "Sou especialista em políticas públicas na Sepog de Rondônia. Estudo se a emenda Pix mudou quem consegue receber recursos federais. Para captar um convênio, o município precisa de capacidade técnica; para receber uma emenda Pix, não. Em Rondônia, a Pix passou a emenda via convênio em 2023 e chega aos 52 municípios, com a menor concentração de todos os tipos de recurso. Quero testar, com um painel nacional de 2015 a 2025, se a vantagem dos municípios com mais capacidade diminuiu depois da Pix e se voltou com a exigência de plano de trabalho em 2025. Já tenho a base montada; preciso de orientação para o desenho de avaliação."

## 11. Cronograma proposto (2027)

| Período | Etapa |
|---|---|
| Jan–fev | Orientador definido; pré-projeto revisado; base nacional |
| Mar–abr | Variáveis de capacidade (MUNIC, taxa de aprovação), população, inflação, TSE |
| Mai–jul | Estimação (DiD e estudo de eventos) e testes de robustez |
| Ago–set | Artigo para evento (Consad, EBAP) e Prêmio Tesouro ou SOF |
| Out–dez | Redação, produto técnico e qualificação |

## Referências

- Araujo, G. L.; Sousa Junior, W. F. M.; Santos Junior, R. B. (2026). *O poder legislativo e o orçamento federal: uma radiografia das transferências especiais (2020–2024)*. SciELO Preprints. https://preprints.scielo.org/index.php/scielo/preprint/download/17817/36653/37554
- Viotti, J. M. L.; Brasil, J. C. (2026). *Entre emendas e entregas: capacidades estatais e execução de obras custeadas pelas emendas parlamentares nos municípios brasileiros*. 14º Prêmio SOF. https://repositorio.enap.gov.br/bitstream/1/9901/1/2%C2%AA%20MH%2014%C2%BA%20Pr%C3%AAmio%20SOF.pdf
- Cavalcanti, F. M. S. (2025). *Financiamento do SUS e emendas parlamentares*. Ipea, TD 3149.
- Soares, M. M.; Melo, B. G. (2016). Condicionantes políticos e técnicos das transferências voluntárias da União aos municípios. *RAP*. [conferir referência completa]
- Brollo, F.; Nannicini, T. (2012). Tying your enemy's hands in close races. *APSR*. [conferir]
- Gomide, A.; Pires, R. (orgs.) (2014). *Capacidades estatais e democracia*. Ipea.
- STF, ADPF 854: decisões de fev/2025, jun/2026 e ago/2026 sobre transferências especiais.
