# Prompt da dashboard

## Versão 1: o briefing inicial

> Crie uma dashboard em HTML, em um arquivo único, com as 100 vendas da base tratada.
>
> **Perguntas de negócio**
> 1. Quanto do valor negociado já foi entregue ao cliente?
> 2. Cada família de carro ganha pelo volume ou pelo preço?
> 3. Quais estados concentram as vendas?
>
> **Filtros:** família do modelo, estado, ano do modelo e forma de pagamento. Todos os números, gráficos e a tabela precisam respeitar o mesmo recorte.
>
> **Topo:** quantidade de vendas, valor negociado, valor cancelado e preço médio.
>
> **Visual:** inspirado no painel de instrumentos do carro, com um conta-giros que mostra a parte entregue. Fundo claro, prata. O vermelho aparece só no ponteiro. Não use logotipo, foto nem fonte da Porsche.
>
> **Regras dos dados**
> - Venda cancelada não conta como receita nas perguntas 2 e 3.
> - Data inválida continua inválida. Não invente uma data.
> - Não coloque nome de cliente nem de vendedor no HTML.
>
> **Qualidade:** funcionar no celular e no teclado, com tabela para conferir os dados e aviso quando o filtro não encontrar nada.

## O que mudou até a versão final

Estes foram os ajustes feitos depois de ver a primeira tela pronta:

| O que apareceu | Pedido de ajuste |
|---|---|
| O ponteiro passava por cima do número 40 | Encurte o ponteiro para ele parar antes dos números. |
| No celular, "Panamera" quebrava em duas linhas | Dê mais espaço ao nome da família e menos às barras. |
| O Macan aparecia com 78,7 mil no texto e 79 mil no gráfico | Use o mesmo arredondamento nos dois lugares. |

Algumas decisões entraram durante a construção, além do briefing:

- O arco do conta-giros mostra as três situações (entregue, em andamento e cancelada), não só a parte entregue.
- Clicar em uma família ou em um estado aplica o filtro.
- Ao escolher um estado, a terceira pergunta passa a mostrar as cidades dele.
- O filtro fica no endereço da página, então dá para compartilhar um recorte pronto.

## Prompt final

> Crie uma dashboard em HTML, em um arquivo único, com as 100 vendas da base tratada. Ela responde: (1) quanto do valor negociado já foi entregue, (2) se cada família ganha pelo volume ou pelo preço e (3) quais estados concentram as vendas. Ao escolher um estado, a pergunta 3 mostra as cidades.
>
> Filtros de família, estado, ano do modelo e pagamento valem para todos os números, gráficos e a tabela, e ficam no endereço da página. Clicar em uma família ou estado também filtra. No topo: vendas, valor negociado, preço médio e valor cancelado.
>
> O visual lembra o painel de instrumentos: fundo prata, conta-giros com as três situações da venda e vermelho só no ponteiro, que não pode cobrir os números. Sem logotipo, foto ou fonte da Porsche.
>
> Cancelada não conta nas perguntas 2 e 3. Data inválida continua vazia. Não inclua nome de cliente nem de vendedor. Use o mesmo arredondamento em textos e gráficos. Precisa funcionar no celular, no teclado e avisar quando o filtro não encontrar vendas.
