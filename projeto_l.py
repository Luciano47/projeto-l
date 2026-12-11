#!/usr/bin/env python3
"""Projeto L — Lista de compras inteligente.

Itens com quantidade, preço estimado e categoria; mostra o total
estimado e agrupa a lista por categoria (corredor do mercado).

Uso:
    python3 projeto_l.py           # demo com uma lista de exemplo
    python3 projeto_l.py --teste   # roda os testes internos
"""

import sys
from collections import defaultdict


class Item:
    def __init__(self, nome, quantidade, preco_unitario, categoria):
        if quantidade <= 0 or preco_unitario < 0:
            raise ValueError("quantidade deve ser > 0 e preço >= 0")
        self.nome = nome
        self.quantidade = quantidade
        self.preco_unitario = preco_unitario
        self.categoria = categoria

    @property
    def subtotal(self):
        return self.quantidade * self.preco_unitario


class ListaDeCompras:
    def __init__(self):
        self.itens = []

    def adicionar(self, nome, quantidade, preco_unitario, categoria):
        self.itens.append(Item(nome, quantidade, preco_unitario, categoria))
        return self

    def total_estimado(self):
        return sum(item.subtotal for item in self.itens)

    def agrupar_por_categoria(self):
        grupos = defaultdict(list)
        for item in self.itens:
            grupos[item.categoria].append(item)
        return dict(sorted(grupos.items()))

    def mostrar(self):
        print("🛒 Lista de compras inteligente\n")
        for categoria, itens in self.agrupar_por_categoria().items():
            print(f"[{categoria}]")
            for item in itens:
                print(f"   {item.quantidade} x {item.nome} "
                      f"(R$ {item.preco_unitario:,.2f}) = R$ {item.subtotal:,.2f}")
        print(f"\n💰 Total estimado: R$ {self.total_estimado():,.2f} "
              f"({len(self.itens)} itens)")


def lista_exemplo():
    return (ListaDeCompras()
            .adicionar("Arroz 5kg", 1, 24.90, "Mercearia")
            .adicionar("Feijão 1kg", 2, 8.50, "Mercearia")
            .adicionar("Leite 1L", 6, 5.49, "Laticínios")
            .adicionar("Queijo minas 500g", 1, 19.90, "Laticínios")
            .adicionar("Banana (dúzia)", 1, 7.99, "Hortifruti")
            .adicionar("Sabonete", 4, 2.99, "Higiene"))


def testar():
    lista = lista_exemplo()
    esperado = 24.90 + 2 * 8.50 + 6 * 5.49 + 19.90 + 7.99 + 4 * 2.99
    assert abs(lista.total_estimado() - esperado) < 0.001
    grupos = lista.agrupar_por_categoria()
    assert list(grupos) == ["Higiene", "Hortifruti", "Laticínios", "Mercearia"]
    assert len(grupos["Mercearia"]) == 2 and len(grupos["Laticínios"]) == 2
    assert ListaDeCompras().total_estimado() == 0
    try:
        Item("X", 0, 1.0, "Teste")
        raise AssertionError("quantidade zero deveria dar erro")
    except ValueError:
        pass
    print("OK - projeto_l.py: todos os testes passaram")


if __name__ == "__main__":
    if "--teste" in sys.argv:
        testar()
    else:
        lista_exemplo().mostrar()
