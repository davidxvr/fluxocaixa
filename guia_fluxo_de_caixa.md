# O Guia Definitivo do Fluxo de Caixa: Da Previsão à Liquidação

Para que um fluxo de caixa seja uma ferramenta de gestão real e não apenas um retrovisor financeiro, ele precisa ir muito além de registrar o que já foi pago ou recebido. Ele é um ecossistema vivo que flutua entre três dimensões de tempo: o que imaginamos que vai acontecer, o que já aconteceu mas ainda não virou dinheiro, e o dinheiro de fato na conta.

## 1. A Dinâmica das Três Camadas (O Motor do Fluxo)

Tudo o que entra e sai da empresa gravita obrigatoriamente nestas três camadas, que mudam de lugar conforme o tempo avança.

* **Previsão (O Futuro):** É o evento cujo "fato gerador" ainda não existe, mas que você sabe que vai acontecer porque a empresa opera diariamente. Quanto mais para frente você olha no tempo, maior é a proporção de previsões no seu fluxo em relação ao que está realizado. Se você está analisando o dia de amanhã, e amanhã for um sábado (dia sem operação), você não terá previsão de receita para aquele dia, deslocando o fluxo.
* **Realizado (O Presente Transitório):** É a venda feita hoje ou a compra com nota fiscal já lançada no sistema a vencer. Por exemplo, uma venda de R$ 50.000 feita hoje, ao amanhecer de amanhã, deixa de ser "previsão" e vira "realizado", pois a venda ocorreu, mas o dinheiro ainda não está disponível.
* **Liquidado (O Fato Consumado):** É quando o ciclo se encerra. O dinheiro foi depositado no banco (recebimento) ou a conta foi paga, e o valor foi devidamente conciliado.

## 2. O Detalhamento das Entradas: O "Encaixe da Receita"

A maior falha dos fluxos de caixa é tratar a receita como um bloco único. O segredo é mapear exatamente quando o dinheiro físico estará disponível para uso, o que é chamado de "encaixe da receita".

**A. Distribuição Sazonal e Peso dos Dias**
Você não deve pegar a meta mensal de vendas e dividir igualmente por 30 dias. É preciso usar o histórico de vendas para entender o "peso" de cada dia da semana. Por exemplo, terças e sextas-feiras podem ser historicamente mais fortes que quartas e quintas. Também é necessário considerar o comportamento de vendas da última semana do mês, que costuma ser mais agressiva devido ao fechamento de metas.

**B. Mapeamento por Meio de Pagamento (D+X)**
Cada forma de pagamento tem um tempo de "encaixe" diferente no caixa da empresa:
* **Dinheiro e Débito:** Geralmente entram em "D+1" (dia seguinte). O débito cai líquido na conta, enquanto o dinheiro em espécie depende da rota do motorista ou do dia de depósito no banco.
* **Cheque:** Exige tempo físico para depósito e o prazo bancário de compensação antes de virar saldo disponível.
* **Cartão de Crédito e Boleto:** Uma venda parcelada em três vezes no boleto ou cartão significa que 1/3 do valor da venda de hoje só entrará no fluxo de caixa em 30 dias, outro terço em 60 dias, e assim por diante.
* **Notas de Crédito:** O nascimento de uma nota de crédito também deve ser considerado como uma entrada no sistema.

**D. A Hierarquia dos Cartões e Antecipações no Painel**
No visual do painel final, o dinheiro de cartões de crédito e as taxas/antecipações devem ser demonstrados em uma estrutura hierárquica clara. Como as operadoras (Safrapay, Cielo, LM, etc.) atuam como os "portadores" ou "fornecedores", a apresentação deve ficar assim:

* **ENTRADAS**
  * **CARTÃO** (Totalizador)
    * SAFRAPAY: R$ 500,00
    * CIELO: R$ 200,00
    * LM: R$ 100,00
* **SAÍDAS**
  * **ANTECIPAÇÕES** (Totalizador)
    * SAFRAPAY: R$ -800,00

**C. A Gestão do Risco e Inadimplência**
Não se pode projetar que 100% do que foi vendido a prazo será recebido perfeitamente. Você deve criar uma tabela separando recebíveis "com risco" e "sem risco".
Na própria largada da previsão, você deve aplicar um "degrau" de inadimplência. Se o histórico mostra que cheques têm 3% de inadimplência, esse valor já deve ser descontado na projeção inicial.
Paralelamente, deve-se projetar a recuperação de recebíveis de clientes inadimplentes do passado, pois esse dinheiro também compõe o caixa.

## 3. O Detalhamento das Saídas: O "Desencaixe"

Assim como as receitas, as saídas exigem precisão além da contabilidade. O Demonstrativo de Resultados (DRE) não é suficiente para gerir o caixa, pois o fluxo de caixa opera sob o regime de caixa, não de competência.

**Regra de Ouro da Visualização (Contas a Pagar):** Todo o Contas a Pagar deve ser obrigatoriamente agrupado primeiro por **Pacote de Despesas**, seguido de um sub-agrupamento por **Contas Patrimoniais**. Essa hierarquia em dois níveis é o padrão estrutural inegociável para a análise de saídas, garantindo que a gestão entenda a macro-destinação dos recursos antes de chegar ao fornecedor analítico. *(Nota arquitetural: As bases de dados devem ser modeladas para prover estes dois atributos).*

**A. Despesas Operacionais (Orçamento)**
A maioria das despesas mapeadas no DRE é recorrente dentro do mês e mais fácil de prever. Contudo, você deve separar gastos com terceiros e sazonalidades trabalhistas, como férias, que podem impactar fortemente meses específicos, como novembro e dezembro.

**B. Saídas Não-Operacionais (CAPEX e Sócios)**
O que sai do caixa e não está no DRE?
* **CAPEX:** Compras de ativos, como máquinas, computadores, mesas e cadeiras.
* **Dividendos:** A distribuição de lucros para os sócios, que deve ser estipulada na projeção financeira.

**C. Compras de Mercadorias e o Engano do CMV**
Você não pode usar o CMV (Custo da Mercadoria Vendida) do DRE para projetar saídas no fluxo de caixa. O CMV olha para o custo do que foi vendido, sem impostos. No caixa, você precisa olhar para o que foi comprado.
É preciso criar uma planilha de projeção de compras baseada no histórico de pagamento e participação dos fornecedores. A nota do fornecedor que você paga tem impostos embutidos, e esse desembolso total é o que afeta o seu saldo bancário, não o valor líquido do CMV.

**D. A Realidade dos Impostos**
O imposto que sai do caixa é diferente do imposto apurado nas saídas do DRE. No fluxo de caixa, o imposto a ser pago é o resultado dos débitos (impostos sobre as vendas/saídas) subtraído dos créditos (impostos recuperáveis sobre compras e despesas, como PIS/COFINS). O valor real da guia gerada é o que entra no "desencaixe".

## 4. O Fechamento: A Camada Financeira

A projeção financeira (empréstimos e amortizações) é a última etapa do fluxo de caixa, pois ela é a resposta a todo o trabalho anterior.
Após cruzar as previsões de vendas diárias (receitas) com as projeções de compras, despesas, CAPEX e impostos (saídas), o fluxo mostrará se haverá um "buraco" (falta de caixa) no futuro.
Com esse diagnóstico, você projeta, na linha de previsão, onde e quando captará empréstimos para cobrir a falta.
Nesta mesma visão, você projeta quando pagará e amortizará essas dívidas.
Quando o dinheiro do empréstimo finalmente é captado de fato, ele sai da "previsão", sobe para "realizado/liquidado" e as parcelas entram no seu contas a pagar normal.

## 5. O Ciclo de Vida do Fluxo: A Calibragem (Dica Prática)

Uma projeção sem revisão é apenas um palpite. O processo de melhoria contínua funciona assim:
* **Congele a Foto:** Quando você terminar de montar a peça de projeção (receitas, saídas, saldos), tire uma "foto" desse cenário e guarde-a.
* **Execute e Compare:** Deixe o mês rodar. Depois de um tempo, coloque a "foto" da previsão lado a lado com o que foi de fato Realizado e Liquidado no mesmo período.
* **Ajuste as Premissas:** Se a sua foto previa a entrada de R$ 7 a 8 milhões em novembro, mas o caixa liquidou R$ 10 milhões, há um erro nas suas premissas iniciais. Você pode ter subestimado as vendas ou errado a taxa de inadimplência. Descubra onde errou e ajuste os percentuais para que a projeção do próximo mês seja ainda mais fiel à realidade.

## 6. Arquitetura de Dados Oficial (Modelo Estrela Viasoft)

Para suportar todas as camadas gerenciais acima (Previsão, Realizado e Liquidado), o fluxo de caixa é construído sob um **Modelo Estrela (Star Schema)** rígido, que espelha as regras de negócio do ERP Viasoft. Ficam expressamente descartadas tabelas não oficiais como `CAIXA` ou `LANFINPREV`.

### A. Tabelas Fato (O Motor do Fluxo)
A consolidação matemática se dá pela união (Append/Union) das seguintes regras. Toda a base coexiste numa **linha do tempo unificada (Calendário)**.
1. **Fato 1 - Entradas Realizadas:** `DUPRECACERFIN` + `DUPREC` + `LANFIN`. Tudo o que foi faturado e teve acerto financeiro liquidado (Positivo).
2. **Fato 2 - Saídas Realizadas:** `DUPPAGACERFIN` + `DUPPAG` + `LANFIN`. Tudo o que foi comprado e teve acerto financeiro liquidado. **Valores sempre multiplicados por -1.**
3. **Fato 3 - Fluxo Projetado:** A carteira a vencer. Construída estritamente através das tabelas de duplicatas ativas (`DUPREC` e `DUPPAG`) sob o filtro inegociável de `QUITADA = 'N'`. (Saídas da DUPPAG multiplicadas por -1).

### B. Tabelas Dimensão (Os Dicionários Analíticos)
A tabela Fato unificada não possui nomes, apenas IDs. Para obter a visão gerencial detalhada, ela deve cruzar exclusivamente com três dimensões:
* **Dimensão 1 (Clientes e Fornecedores):** Tabela `PESSOADOC`. Traduz o `IDPESS` para sabermos exatamente com quem o dinheiro está circulando.
* **Dimensão 2 (Contas e Locais de Pagamento):** Tabela `PORTADOR`. Traduz o `IDPORTADOR`. Define tanto a "Conta Bancária Raiz" onde o dinheiro cai, quanto a forma de pagamento que foi utilizada.
* **Dimensão 3 (Plano de Contas Gerencial):** Tabela `FLUXOGRUPO`. Traduz o `IDFLUXOGRUPO`, responsável por classificar as receitas e despesas nas quebras analíticas (DRE/Caixa).
