from base import Q, ctx
TIPS = {
 "l-local": "Vuelve a la línea exacta del texto: la opción correcta dice lo mismo con otras palabras.",
 "l-conect": "Identifica la relación que crea el conector: contraste, causa, consecuencia, ejemplo o conclusión.",
 "l-estruct": "Para tesis, síntesis o título: la opción correcta abarca TODO el texto, no un detalle.",
 "l-voces": "Pregunta quién habla: narrador, personaje, autor o una voz que el autor cita.",
 "l-literario": "En literatura, las imágenes y comparaciones dicen más de lo literal: tradúcelas a una emoción o idea.",
 "l-disc": "En textos discontinuos, cruza los datos de la tabla o gráfica con el texto; no supongas lo que no aparece.",
 "l-filo": "En textos filosóficos, ubica la postura del autor, sus razones y contra quién argumenta.",
 "l-falacias": "Evalúa si la razón realmente apoya la conclusión: busca generalizaciones, saltos y supuestos ocultos.",
 "l-intencion": "Intención = verbo (informar, persuadir, criticar, narrar). Mira qué hace la mayor parte del texto.",
 "l-intertext": "Relaciona el texto con su contexto (época, debate, otro texto): ¿a qué conversación pertenece?",
}
_n = [0]
def text(id, ti, ty, b, **kw):
    return ctx(id, ti, ty, b, **kw)
def qs(x, items):
    """items: (comp, tema, nivel, pregunta, [correcta, d1, d2, d3], explicación[, tip])"""
    for it in items:
        c, t, n, q, o, e = it[:6]; h = it[6] if len(it) > 6 else TIPS[t]
        _n[0] += 1
        Q(f"l5-{_n[0]:03d}", c, t, n, q, o, e, h, x)
