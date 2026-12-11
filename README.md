# Projeto L — Lista de compras inteligente 🛒

Lista de compras em Python (só biblioteca padrão): cada item tem quantidade, preço unitário estimado e categoria. O programa agrupa os itens por categoria (corredor do mercado) e calcula o total estimado da compra.

## Como rodar

```bash
python3 projeto_l.py           # demonstração com uma lista de exemplo
python3 projeto_l.py --teste   # roda os testes internos
```

## O que o programa faz

- Classes `Item` e `ListaDeCompras` (orientação a objetos)
- Subtotal por item (quantidade × preço) e total estimado
- Agrupamento por categoria em ordem alfabética
- Valida quantidade e preço (quantidade zero gera erro claro)
- Tem modo de teste com verificações (`assert`) que imprime `OK` se tudo passar
