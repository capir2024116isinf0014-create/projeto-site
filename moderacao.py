"""Moderação: bloqueio de abuso e alerta de risco. Roda no servidor, nunca no navegador."""
import re
import unicodedata

AVISO_RISCO = ("Sinto muito que esteja tão difícil. Você não está sozinho. Ligue agora para o 188, "
               "o CVV, gratuito e 24 horas, ou fale com um adulto de confiança.")

_LEET = str.maketrans({"0": "o", "1": "i", "3": "e", "4": "a", "5": "s", "@": "a", "$": "s"})


def _sem_acento(t):
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if unicodedata.category(c) != "Mn")


def _colapsar(t):
    """'merdaaa' -> 'merda'. Aplicado ao texto e aos termos para casarem."""
    return re.sub(r"(.)\1+", r"\1", t)


def normalizar(texto):
    t = _sem_acento(texto).translate(_LEET)
    # junta letras soltas: "f d p" -> "fdp"
    t = re.sub(r"\b(?:[a-z][\s.\-_*]+){2,}[a-z]\b", lambda m: re.sub(r"[\s.\-_*]", "", m.group(0)), t)
    return _colapsar(t)


TERMOS_ABUSO = [
    "idiota", "imbecil", "retardado", "retardada", "babaca", "otario", "otaria", "fdp",
    "desgracado", "desgracada", "merda", "porra", "caralho", "vagabundo", "vagabunda",
    "cretino", "trouxa", "viado", "sapatao", "mongol", "vai se foder", "vai se fuder",
    "cala a boca", "odeio voce", "puta", "foda-se", "arrombado", "traveco", "crioulo", "senzala",
]
_ABUSO = re.compile(r"(?<![a-z])(" + "|".join(_colapsar(_sem_acento(t)) for t in TERMOS_ABUSO) + r")(s|es)?(?![a-z])")
# falar mal de si mesmo é desabafo, não ofensa: "me sinto um idiota" passa
_AUTO = re.compile(r"(me sinto|me senti|eu sou|sou|me acho|me achei|fui|estou|to)\s+(um|uma)?\s*$")

_RISCO = re.compile("|".join(_colapsar(p) for p in [
    r"quer(o|ia) morrer", r"vontade de morrer", r"me matar", r"suicid", r"nao quero (mais )?viver",
    r"nao aguento mais viver", r"nao vale a pena viver", r"tirar (a )?minha vida",
    r"acabar com (tudo|minha vida)", r"me machucar", r"me cortar", r"automutila", r"quer(o|ia) sumir",
    r"sumir pra sempre", r"melhor sem mim", r"nao tenho motivo pra viver", r"overdose",
    r"tomar todos os remedios", r"desistir de tudo", r"estou em perigo", r"nao estou segur[oa]",
    r"preciso de ajuda urgente",
]))


def tem_abuso(texto):
    n = normalizar(texto)
    return any(not _AUTO.search(n[max(0, m.start() - 25):m.start()]) for m in _ABUSO.finditer(n))


def tem_risco(texto):
    return bool(_RISCO.search(normalizar(texto)))
