# Dashboard de vendas da Porsche

Dashboard interativa com 100 vendas, em um único arquivo HTML. Foi feita para o desafio "Criando uma Dashboard da Porsche com Agentes de IA", da DIO.

**Dashboard publicada:** https://goeckinge-code.github.io/dashboard-vendas-porsche/

![Dashboard com a base completa](imagens/dashboard-completa.png)

## As três perguntas de negócio

| Pergunta | Por que escolhi | Resposta na base completa |
|---|---|---|
| Quanto do valor negociado já foi entregue? | Venda fechada ainda não é carro na mão do cliente. | US$ 5,08 mi de US$ 12,83 mi (39,6%). Outros US$ 7,12 mi estão em andamento e US$ 625 mil foram cancelados. |
| Cada família ganha pelo volume ou pelo preço? | Duas famílias podem vender parecido por motivos opostos. | O 911 lidera nos dois: 22 vendas e média de US$ 189 mil. O Macan tem 17 vendas, mas a menor média, US$ 79 mil. |
| Quais estados concentram as vendas? | Mostra onde a operação depende de poucos lugares. | Texas e Califórnia somam 32,8% do valor, entre 32 estados com venda válida. |

As perguntas 2 e 3 não contam as 7 vendas canceladas.

## Exemplo de filtro

Com a família 911, a parte entregue sobe para 42,3% e a Califórnia passa o Texas. [Abrir esse recorte](https://goeckinge-code.github.io/dashboard-vendas-porsche/#familia=911)

![Dashboard filtrada pela família 911](imagens/filtro-911.png)

Há filtros de família, estado, ano do modelo e pagamento. Clicar em uma família ou estado no gráfico também filtra. [Tela no celular](imagens/celular.png)

## Tratamento da base

A [planilha do desafio](https://hermes.dio.me/files/assets/8683bed0-cc33-4e06-bca9-04db9c31f9e2.xlsx) traz cada campo em duas versões, a crua e a sanitizada. O tratamento foi feito em Python, em [`ferramentas/preparar_base.py`](ferramentas/preparar_base.py):

1. Ficaram só as colunas sanitizadas.
2. Preço e ano, que estavam como texto, viraram número.
3. A família do modelo (911, 718, Taycan, Panamera, Macan ou Cayenne) foi criada a partir do nome.
4. As 10 situações de entrega foram agrupadas em três: entregue, em andamento e cancelada.
5. As 24 datas `INVALID` ficaram vazias. A maioria não existe no calendário, como 30 de fevereiro. Três, como `2024/15/07`, podem ser dia e mês trocados, mas não adivinhei. As vendas continuam nos totais, porque o preço é válido.
6. Os nomes de clientes e vendedores saíram, porque a base vai embutida no HTML.

O resultado está em [`dados/vendas_tratadas.csv`](dados/vendas_tratadas.csv).

## Ferramenta e prompt

A dashboard foi feita com o Claude, um agente de IA, usando skills de design de interface e de visualização de dados. É o segundo caminho do desafio, o do agente com skill. O ChatGPT com Canvas não foi usado, então não há comparação entre os dois.

O prompt inicial, os ajustes e a versão final estão em [`PROMPT.md`](PROMPT.md).

## Testes

- 101 combinações de filtro foram comparadas com um cálculo separado em pandas, sem divergência. Em 13 delas não há vendas, e a tela mostra o aviso.
- A página abriu sem erros no console e sem rolagem lateral em tela de 390 px.

O script está em [`ferramentas/testar_filtros.py`](ferramentas/testar_filtros.py).

## Limites

- A base é de estudo e tem datas até 2027. Ela não representa vendas reais da Porsche.
- Com 100 vendas, recortes pequenos mostram casos, não tendências.
- A dashboard não tem gráfico por mês, porque quase um quarto das datas é inválido.

## Autor

Eduardo Goecking Guedes, com ajuda de IA (Claude) na construção, nos testes e na documentação.

Projeto sem vínculo com a Porsche. A fonte Saira é usada sob a [licença OFL](licencas/SAIRA-OFL.txt).
