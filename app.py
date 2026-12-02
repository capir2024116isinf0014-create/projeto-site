"""Mente em Foco: rede anônima de apoio emocional (Flask).   Rodar:  python app.py"""
from flask import Flask, jsonify, render_template, request

import ia
import moderacao
import reflexao
import sessoes
from dados import OPCOES, PERGUNTAS, PERSONAGENS, PULAR, RESPIRACAO, ROTULOS

app = Flask(__name__)


def _dados():
    return request.get_json(silent=True) or {}


def _contexto(bruto):
    """Valida os temas vindos da reflexão (só temas, nunca respostas)."""
    if not isinstance(bruto, dict):
        return None
    areas = [a for a in bruto.get("areas", []) if a in ROTULOS][:2] if isinstance(bruto.get("areas"), list) else []
    return {"areas": areas, "seguranca": bool(bruto.get("seguranca"))}


@app.get("/")
def index():
    cfg = {
        "personagens": [{k: p[k] for k in ("nome", "img", "cor", "descricao", "tom", "velocidade")} for p in PERSONAGENS],
        "perguntas": [{k: d[k] for k in ("chave", "titulo", "cor", "intro", "itens", "sensivel")} for d in PERGUNTAS],
        "opcoes": OPCOES, "pular": PULAR, "respiracao": RESPIRACAO,
    }
    return render_template("index.html", personagens=PERSONAGENS, cfg=cfg, ia_ativa=ia.ia_ativa())


@app.post("/api/iniciar")
def iniciar():
    d = _dados()
    papel, ch = d.get("papel"), d.get("personagem")
    if papel not in ("estudante", "ouvinte") or ch not in range(len(PERSONAGENS)):
        return jsonify(erro="pedido inválido"), 400
    ctx = _contexto(d.get("ctx"))
    sid = sessoes.criar(papel, ch, ctx)
    fala = ia.abertura(ch, papel, ctx)
    total = sessoes.adicionar(sid, "bot", fala)
    return jsonify(id=sid, abertura=fala, total=total,
                   risco_inicial=bool(ctx and ctx["seguranca"] and papel == "estudante"))


@app.post("/api/enviar")
def enviar():
    d = _dados()
    sid, texto = d.get("id", ""), str(d.get("texto", "")).strip()[:400]
    if not texto or not sessoes.obter(sid):
        return jsonify(erro="sem sessão"), 409
    if moderacao.tem_abuso(texto):          # mensagem barrada: nem é guardada
        return jsonify(bloqueada=True, aviso="Mensagem bloqueada: ofensas e xingamentos não são enviados aqui. "
                                             "Reescreva sem xingar.")
    total = sessoes.adicionar(sid, "eu", texto)
    if moderacao.tem_risco(texto):          # alerta de risco: CVV 188 na hora
        total = sessoes.adicionar(sid, "bot", moderacao.AVISO_RISCO)
        return jsonify(risco=True, resposta=moderacao.AVISO_RISCO, total=total)
    return jsonify(ok=True, total=total)


@app.post("/api/responder")
def responder():
    sid = _dados().get("id", "")
    s = sessoes.obter(sid)
    if not s:
        return jsonify(erro="sem sessão"), 409
    fala = ia.responder(s)
    return jsonify(resposta=fala, total=sessoes.adicionar(sid, "bot", fala))


@app.post("/api/encerrar")
def encerrar():
    sessoes.encerrar(_dados().get("id", ""))
    return jsonify(ok=True)


@app.post("/api/avaliar")
def avaliar():
    nota = _dados().get("nota")
    if isinstance(nota, int) and 1 <= nota <= 5:
        sessoes.avaliar(nota)
    return jsonify(ok=True)


@app.post("/api/reflexao")
def refletir():
    return jsonify(reflexao.montar_resultado(_dados().get("respostas")))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, threaded=True)
