"""Espaço de reflexão: calcula os temas de cuidado a partir das respostas.

Não é diagnóstico. As respostas chegam, são usadas no cálculo e descartadas: nada é guardado.
"""
from dados import (AJUDA_PROFISSIONAL, PERGUNTAS, ROTULOS, ROTULOS_FORTES, SUGESTOES)

VALIDOS = {"0", "1", "2", "3", "x"}      # "x" = "Prefiro não responder"


def limpar(respostas):
    """Aceita só o formato esperado; qualquer outra coisa vira 'sem resposta'."""
    saida = {}
    for d in PERGUNTAS:
        itens = respostas.get(d["chave"]) if isinstance(respostas, dict) else None
        itens = itens if isinstance(itens, list) else []
        saida[d["chave"]] = [x if x in VALIDOS else None for x in itens[:len(d["itens"])]]
    return saida


def calcular(respostas):
    seguranca = pulou = False
    indice = pesos = 0.0
    niveis = {}
    for d in PERGUNTAS:
        bruto = respostas.get(d["chave"], [])
        valores = [int(x) for x in bruto if x not in (None, "x")]
        if d["sensivel"]:
            seguranca = seguranca or any(v > 0 for v in valores)
            pulou = pulou or "x" in bruto
            continue
        if not valores:
            continue
        p = sum(valores) / (3 * len(valores))
        if d["positivo"]:
            p = 1 - p
        niveis[d["chave"]] = p
        indice += p * d["peso"]
        pesos += d["peso"]
    geral = indice / pesos if pesos else 0
    humor, ansiedade = niveis.get("humor", 0), niveis.get("ansiedade", 0)
    nivel = 0 if geral < .25 else 1 if geral < .4 else 2 if geral < .55 else 3
    nivel = max(nivel, 3 if humor >= .6 or ansiedade >= .7 else 2 if humor >= .4 or ansiedade >= .5 else 0)
    if seguranca:
        nivel = 3
    ordenados = sorted(niveis.items(), key=lambda e: -e[1])
    return {"nivel": nivel, "seguranca": seguranca, "pulou": pulou,
            "areas": [k for k, p in ordenados if p >= .4][:2],
            "fortes": [k for k, p in niveis.items() if p < .2]}


def montar_resultado(respostas):
    """Devolve tudo que a tela precisa para mostrar o resultado."""
    r = calcular(limpar(respostas))
    areas = r["areas"]
    if areas:
        abertura = ("Nestas duas semanas, o que apareceu com mais força foi "
                    + " e ".join(ROTULOS[k] for k in areas)
                    + ". Isso não é um rótulo: é um mapa de onde um cuidado extra pode ajudar agora. "
                      "Aqui vão sugestões pensadas para isso.")
    else:
        abertura = ("Pelo que você contou, nada pesou demais nestas duas semanas. Mesmo assim, aqui vão "
                    "ideias para manter o equilíbrio e cuidar de você.")
    cores = {d["chave"]: d["cor"] for d in PERGUNTAS}
    sugestoes = [dict(SUGESTOES[k], cor=cores[k]) for k in (areas or ["bem"])]
    fortes = ("O que parece mais firme em você agora: "
              + ", ".join(ROTULOS_FORTES[k] for k in r["fortes"]) + ". Isso é um recurso seu."
              ) if r["fortes"] else None
    return {"nivel": r["nivel"], "seguranca": r["seguranca"], "pulou": r["pulou"], "areas": areas,
            "ajuda": AJUDA_PROFISSIONAL[r["nivel"]], "abertura": abertura,
            "sugestoes": sugestoes, "fortes": fortes}
