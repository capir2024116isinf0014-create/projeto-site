"""Fala dos ouvintes virtuais.

Com a variável de ambiente ANTHROPIC_API_KEY, o texto da conversa é enviado à API da
Anthropic para gerar a resposta no "jeito" de cada personagem. Sem a chave (ou se a
chamada falhar), usa as falas pré-programadas de dados.py e nada sai do servidor.
"""
import json
import os
import urllib.request

from dados import ABERTURAS, FALAS_RESERVA, PERSONAGENS, ROTULOS

MODELO = os.environ.get("ANTHROPIC_MODEL", "claude-haiku-5-5")
REGRAS = ("Responda em português do Brasil com no máximo 2 frases, pois serão lidas em voz alta. "
          "Sem emojis, listas ou diagnósticos. Devolva só a fala.")


def ia_ativa():
    return bool(os.environ.get("ANTHROPIC_API_KEY"))


def abertura(personagem, papel, contexto):
    texto = ABERTURAS[personagem][papel]
    if papel == "estudante" and contexto:
        texto += " Você passou pela reflexão e me trouxe só os temas, não as respostas, e isso já foi corajoso."
        areas = contexto["areas"]
        texto += (f" Se quiser, a gente pode começar por {ROTULOS[areas[0]]}, mas você decide por onde."
                  if areas else " Você decide por onde começar.")
    return texto


def _contexto_reservado(contexto, papel):
    if not contexto or papel != "estudante":
        return ""
    temas = "; ".join(ROTULOS[k] for k in contexto["areas"]) or "nenhum em especial"
    extra = (" Houve sinal de sofrimento intenso: pergunte com carinho como ela está e lembre o CVV (188) "
             "quando fizer sentido.") if contexto["seguranca"] else ""
    return (" Contexto reservado, nunca revele nem cite resultados, números, testes ou diagnósticos: antes da "
            f"conversa a pessoa fez uma reflexão e os temas mais sensíveis para ela hoje são: {temas}. "
            "Conduza com delicadeza para esses temas, uma pergunta aberta por vez, sem forçar e deixando a "
            "pessoa escolher por onde começar." + extra)


def montar_prompt(sessao):
    p = PERSONAGENS[sessao["personagem"]]
    nome = p["nome"]
    hist = "\n".join(("Pessoa" if m["quem"] == "eu" else nome) + ": " + m["texto"] for m in sessao["msgs"][-10:])
    if sessao["papel"] == "estudante":
        intro = (f"Você é {nome}, ouvinte virtual de uma rede anônima de apoio entre colegas do ensino médio. "
                 f"Jeito: {p['estilo']}. Acolha, valide o sentimento e faça no máximo uma pergunta aberta. "
                 "Não dê conselhos, dicas, soluções nem diagnósticos: só escute e reflita o que a pessoa disse. "
                 f"{REGRAS}{_contexto_reservado(sessao['contexto'], 'estudante')}")
    else:
        intro = (f"Você é {nome}, um estudante do ensino médio desabafando de forma anônima sobre estresse e "
                 f"ansiedade com provas. Seu jeito: {p['estilo']}. Fale como adolescente, com sinceridade, "
                 f"reagindo ao que o ouvinte disse. {REGRAS}")
    return f"{intro}\n\nConversa:\n{hist}\n\nPróxima fala de {nome}:"


def _chamar_api(prompt):
    req = urllib.request.Request(
        "https://api.anthropic.com/v1/messages",
        data=json.dumps({"model": MODELO, "max_tokens": 150,
                         "messages": [{"role": "user", "content": prompt}]}).encode(),
        headers={"content-type": "application/json", "anthropic-version": "2023-06-01",
                 "x-api-key": os.environ["ANTHROPIC_API_KEY"]})
    with urllib.request.urlopen(req, timeout=12) as r:
        return json.loads(r.read())["content"][0]["text"].strip()


def responder(sessao):
    if ia_ativa():
        try:
            texto = _chamar_api(montar_prompt(sessao))
            if texto:
                return texto
        except Exception:
            pass                                    # cai nas falas pré-programadas
    falas = FALAS_RESERVA[sessao["personagem"]][sessao["papel"]]
    texto = falas[sessao["n_reserva"] % len(falas)]
    sessao["n_reserva"] += 1
    return texto
