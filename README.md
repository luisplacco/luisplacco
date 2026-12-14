<a href="https://luisplacco.github.io/atlas-de-mates/"><img src="./assets/capa.svg" width="100%" alt="Luis Placco · Automação e algoritmos. Brancas jogam com rei em h5 e peão em f7 contra o rei preto em h7." /></a>

Sou de Bauru, SP. Trabalho com **automação de processos e análise de dados em Python**. Quando um algoritmo me intriga, gosto de ler o artigo original, implementar a ideia e descobrir em que casos ela falha.

[Portfólio](https://luisplacco.github.io/) · [E-mail](mailto:lfelipe0507@gmail.com) · [Todos os repositórios](https://github.com/luisplacco?tab=repositories)

## Atlas de mates

**Que peça você escolheria para o peão em f8?** Na posição da capa, só uma das quatro promoções vence.

[**Jogar no navegador**](https://luisplacco.github.io/atlas-de-mates/) · [Baixar para jogar offline](https://github.com/luisplacco/atlas-de-mates/releases/latest/download/atlas.html) · [Ver o código](https://github.com/luisplacco/atlas-de-mates)

<details>
<summary>Ver a solução e entender o empate</summary>

Escolha a **torre**. O rei preto escapa por g7, mas as brancas conseguem dar mate em seis lances, contando a promoção.

A dama também controla g7. Sem uma casa livre e sem estar em xeque, o rei preto fica afogado. A partida termina empatada.

</details>

Para encontrar outras posições como essa, parti dos xeques-mates e percorri os lances de trás para frente. O [estudo em JavaScript](https://github.com/luisplacco/atlas-de-mates/blob/main/docs/experimentos.md) cobre **44.188.420 posições** em seis finais. No tabuleiro, dá para treinar em 12 desafios contra a melhor defesa.

## Algoritmos do zero

| Estudo em Python | O que dá para testar |
| --- | --- |
| [HyperLogLog](https://github.com/luisplacco/hyperloglog-do-zero) | Quanto erro aparece ao contar valores distintos usando só 4 KiB de registros? Compare dois estimadores nos mesmos dados. |
| [Ordenação adaptativa](https://github.com/luisplacco/ordenacao-adaptativa) | Como o Python aproveita trechos já ordenados? Compare o Timsort com o Powersort e confira a ordem das comparações do `list.sort()`. |
| [ML-KEM](https://github.com/luisplacco/ml-kem-do-zero) | Como duas partes chegam à mesma chave? Acompanhe a implementação didática de criptografia pós-quântica e os resultados de 501 casos de teste do NIST. |

## Aplicativos e automação

- **[SnackTec](https://github.com/luisplacco/snacktec)** foi meu TCC. É um app de pedidos para cantinas escolares, com React Native, Expo e uma [API em Node.js e SQLite](https://github.com/luisplacco/snacktec-api).
- **[Relatório de movimentação](https://github.com/luisplacco/relatorio-movimentacao)** cruza o estoque com as entradas e saídas de aparelhos pelo identificador de cada dispositivo.
- **[Android Provisioning Lab](https://github.com/luisplacco/setupdpc)** explora como configurar aparelhos Android por aproximação com etiquetas NFC.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/luisplacco/luisplacco/output/github-snake-dark.svg" />
  <img src="https://raw.githubusercontent.com/luisplacco/luisplacco/output/github-snake.svg" width="100%" alt="Cobrinha percorrendo meu histórico de contribuições no GitHub" />
</picture>
