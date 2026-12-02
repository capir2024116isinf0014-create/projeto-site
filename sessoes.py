"""Anonimato e armazenamento temporário: tudo fica só na memória e some ao encerrar."""
import threading
import time
import uuid

TEMPO_MAXIMO = 30 * 60          # sessão parada por 30 min é apagada
_lock = threading.Lock()
_sessoes = {}
avaliacoes = [0, 0, 0, 0, 0]    # contagem de 1 a 5 estrelas, sem ID


def criar(papel, personagem, contexto):
    with _lock:
        _limpar()
        sid = uuid.uuid4().hex[:8]                   # ID temporário, sem dado pessoal
        _sessoes[sid] = {"papel": papel, "personagem": personagem, "contexto": contexto,
                         "msgs": [], "n_reserva": 0, "visto": time.time()}
        return sid


def obter(sid):
    with _lock:
        s = _sessoes.get(sid)
        if s:
            s["visto"] = time.time()
        return s


def adicionar(sid, quem, texto):
    """Guarda uma mensagem e devolve quantas existem na sessão."""
    with _lock:
        s = _sessoes.get(sid)
        if not s:
            return None
        s["msgs"].append({"quem": quem, "texto": texto})
        return len(s["msgs"])


def encerrar(sid):
    """Apaga a conversa inteira."""
    with _lock:
        s = _sessoes.pop(sid, None)
        if s:
            s["msgs"].clear()
            s["contexto"] = None


def avaliar(nota):
    with _lock:
        avaliacoes[nota - 1] += 1


def _limpar():
    agora = time.time()
    for sid in [k for k, v in _sessoes.items() if agora - v["visto"] > TEMPO_MAXIMO]:
        _sessoes.pop(sid)
