import os
import webview
from fractions import Fraction
from decimal import Decimal


# ==========================================
# PADRÃO GLOBAL DE SOCORRO (TODAS AS FASES)
# ==========================================

def montar_socorro_final(explicacao, resposta_final):
    """Padrão de Nível 3 (rota de fuga educativa) reutilizável em qualquer fase."""
    return (
        f"🔓 Dica Final (3/3): Sem problemas, vamos destravar juntos!\n"
        f"{explicacao}\n"
        f"👉 Digite {resposta_final} para avançar!"
    )


# ==========================================
# FUNÇÕES AUXILIARES E MOTOR DA FASE 1
# ==========================================

def formatar_numero(valor, tipo):
    if tipo == "fracao":
        if valor.denominator == 1:
            return str(valor.numerator)
        return f"{valor.numerator}/{valor.denominator}"

    if tipo == "decimal":
        dec = Decimal(valor.numerator) / Decimal(valor.denominator)
        texto = format(dec.normalize(), "f")
        return texto.replace(".", ",")

    return str(valor.numerator)


def formatar_base(base_str, tipo):
    if tipo in ("fracao", "decimal"):
        return f"({base_str})"
    return base_str


def gerar_passo_a_passo(base_frac, expoente, tipo):
    """Nível 2: faz as contas intermediárias e deixa só o último passo em aberto."""
    if tipo == "fracao":
        num_passos = " x ".join([str(base_frac.numerator)] * expoente)
        den_passos = " x ".join([str(base_frac.denominator)] * expoente)
        return (
            f"• Parte de cima (numerador): {num_passos}\n"
            f"• Parte de baixo (denominador): {den_passos}\n"
            f"• Agora junte os dois resultados no formato cima/baixo!"
        )

    acumulado = base_frac
    linhas = []
    base_txt = formatar_numero(base_frac, tipo)

    for _ in range(expoente - 2):
        proximo = acumulado * base_frac
        linhas.append(
            f"• {formatar_numero(acumulado, tipo)} x {base_txt} = {formatar_numero(proximo, tipo)}"
        )
        acumulado = proximo

    linhas.append(
        f"• Falta só o último passo: {formatar_numero(acumulado, tipo)} x {base_txt} = ?"
    )
    return "\n".join(linhas)


def gerar_resolucao_completa(base_frac, expoente, tipo):
    """Nível 3: mostra todas as multiplicações fechadas até o resultado final."""
    if tipo == "fracao":
        num_res = base_frac.numerator ** expoente
        den_res = base_frac.denominator ** expoente
        num_passos = " x ".join([str(base_frac.numerator)] * expoente)
        den_passos = " x ".join([str(base_frac.denominator)] * expoente)
        return (
            f"• Parte de cima: {num_passos} = {num_res}\n"
            f"• Parte de baixo: {den_passos} = {den_res}\n"
            f"• Juntando tudo, o resultado é {num_res}/{den_res}."
        )

    acumulado = base_frac
    linhas = []
    base_txt = formatar_numero(base_frac, tipo)

    for _ in range(expoente - 1):
        proximo = acumulado * base_frac
        linhas.append(
            f"• {formatar_numero(acumulado, tipo)} x {base_txt} = {formatar_numero(proximo, tipo)}"
        )
        acumulado = proximo

    return "\n".join(linhas)


def avaliar_fase1(base_str, expoente, tipo, resposta, numero_erro):
    base_frac = Fraction(base_str.replace(",", "."))
    correta = base_frac ** expoente
    base_exib = formatar_base(base_str, tipo)
    correta_txt = formatar_numero(correta, tipo)

    # 0. Acerto
    if resposta == correta:
        return True, f"🎉 Mandou bem! {base_exib}^{expoente} é realmente {correta_txt}."

    # Nível 3 (Socorro garantido a partir do 3º erro)
    if numero_erro >= 3:
        if expoente == 0:
            explicacao = f"Por regra matemática, qualquer número diferente de zero elevado a 0 vale 1. Logo, {base_exib}^0 = 1."
        elif expoente == 1:
            explicacao = f"Quando o expoente é 1, o resultado é sempre a própria base: {base_exib}^1 = {correta_txt}."
        else:
            explicacao = gerar_resolucao_completa(base_frac, expoente, tipo)
            if base_frac == 10:
                explicacao += f"\n✨ Na base 10: o número 1 seguido de {expoente} zeros dá {correta_txt}."
        return False, montar_socorro_final(explicacao, correta_txt)

    # Casos especiais: expoente 0 (Níveis 1 e 2)
    if expoente == 0:
        if numero_erro == 1:
            return False, (
                "💡 Dica (1/3): Cuidado com a pegadinha do zero! Elevar a 0 NÃO é multiplicar por 0.\n"
                "Existe um valor fixo para qualquer número (diferente de zero) elevado a 0."
            )
        return False, (
            f"💡 Dica (2/3): Regra de ouro — qualquer número diferente de zero elevado a 0 sempre vale 1.\n"
            f"Qual número você deve digitar para {base_exib}^0?"
        )

    # Casos especiais: expoente 1 (Níveis 1 e 2)
    if expoente == 1:
        if numero_erro == 1:
            return False, (
                f"💡 Dica (1/3): O expoente indica quantas vezes a base aparece.\n"
                f"Se o expoente é 1, a base {base_str} aparece uma única vez, sozinha!"
            )
        return False, (
            f"💡 Dica (2/3): Quando o expoente é 1, o resultado é sempre a própria base.\n"
            f"Qual é a base de {base_exib}^1?"
        )

    # Expoentes >= 2 — Nível 1
    if numero_erro == 1:
        passos = " x ".join([base_exib] * expoente)
        if resposta == base_frac * expoente:
            resp_txt = formatar_numero(resposta, tipo)
            return False, (
                f"💡 Dica (1/3): Opa! Você fez {base_exib} x {expoente} = {resp_txt}.\n"
                f"Na potência, repetimos a base {expoente} vezes: {passos}."
            )

        dica = f"💡 Dica (1/3): Ainda não! Tente calcular passo a passo: {passos}."
        if tipo == "fracao":
            dica += "\n(Multiplique o número de cima pelo de cima, e o de baixo pelo de baixo.)"
        return False, dica

    # Expoentes >= 2 — Nível 2
    detalhes = gerar_passo_a_passo(base_frac, expoente, tipo)
    mensagem = f"💡 Dica (2/3): Vamos fazer juntos por partes!\n{detalhes}"

    if base_frac == 10:
        mensagem += (
            f"\n✨ Truque da Base 10: escreva o número 1 seguido de {expoente} zeros!"
        )

    return False, mensagem


# ==========================================
# MOTOR DA FASE 2 (PROPRIEDADES)
# ==========================================

def avaliar_fase2(item, resp_exp, numero_erro):
    regra = item["regra"]
    base = item["base"]
    exps = item["expoentes"]
    visiveis = item.get("visiveis", exps)

    # 1ª Propriedade: Multiplicação de mesma base (soma expoentes)
    if regra == "multiplicacao":
        correto = sum(exps)
        conta_txt = " + ".join(str(e) for e in exps)

        if resp_exp == correto:
            return True, f"🎉 Exato! Conservamos a base {base} e somamos os expoentes: {conta_txt} = {correto}."

        if numero_erro >= 3:
            extra = f"Lembre-se que o {base} sozinho tem expoente invisível 1.\n" if None in visiveis else ""
            explicacao = f"{extra}Na multiplicação de mesma base, somamos os expoentes: {conta_txt} = {correto}."
            return False, montar_socorro_final(explicacao, correto)

        if numero_erro == 1:
            if None in visiveis:
                soma_visiveis = sum(e for e in visiveis if e is not None)
                if resp_exp == soma_visiveis:
                    return False, (
                        f"💡 Dica (1/3): Quase lá! Você somou só os expoentes visíveis ({soma_visiveis}), "
                        f"mas esqueceu do expoente invisível!\n"
                        f"Quando o {base} aparece sozinho, qual é o expoente escondido dele?"
                    )

            if len(exps) == 2 and resp_exp == exps[0] * exps[1]:
                return False, (
                    f"💡 Dica (1/3): Opa! Você multiplicou {exps[0]} × {exps[1]} = {resp_exp}.\n"
                    f"Na multiplicação de potências de mesma base, nós SOMAMOS os expoentes!"
                )

            return False, (
                "💡 Dica (1/3): 1ª Propriedade — quando potências de mesma base se multiplicam, "
                "conservamos a base e SOMAMOS os expoentes."
            )

        # Nível 2
        if None in visiveis:
            return False, (
                f"💡 Dica (2/3): O {base} sozinho equivale a {base}¹ (expoente 1).\n"
                f"Agora some os três expoentes: {conta_txt} = ?"
            )
        return False, f"💡 Dica (2/3): Faça a soma direta dos expoentes: {conta_txt} = ?"

    # 2ª Propriedade: Divisão de mesma base (subtrai expoentes)
    if regra == "divisao":
        correto = exps[0] - exps[1]

        if resp_exp == correto:
            return True, f"🎉 Perfeito! Na divisão de mesma base, subtraímos: {exps[0]} - {exps[1]} = {correto}."

        if numero_erro >= 3:
            explicacao = f"Na divisão de mesma base, subtraímos o segundo expoente do primeiro: {exps[0]} - {exps[1]} = {correto}."
            return False, montar_socorro_final(explicacao, correto)

        if numero_erro == 1:
            if resp_exp == exps[0] + exps[1]:
                return False, (
                    f"💡 Dica (1/3): Opa! Você somou ({exps[0]} + {exps[1]} = {resp_exp}), mas a conta é uma DIVISÃO (:).\n"
                    f"Na divisão de potências de mesma base, nós SUBTRAÍMOS os expoentes!"
                )
            return False, (
                "💡 Dica (1/3): 2ª Propriedade — quando potências de mesma base se dividem, "
                "conservamos a base e SUBTRAÍMOS os expoentes."
            )

        return False, f"💡 Dica (2/3): Faça a subtração dos expoentes: {exps[0]} - {exps[1]} = ?"

    # 3ª Propriedade: Potência de potência (multiplica expoentes)
    if regra == "potencia_de_potencia":
        correto = exps[0] * exps[1]

        if resp_exp == correto:
            return True, f"🎉 Show! Na potência de potência, multiplicamos os expoentes: {exps[0]} × {exps[1]} = {correto}."

        if numero_erro >= 3:
            repeticao = " + ".join([str(exps[0])] * exps[1])
            explicacao = (
                f"Multiplicar {exps[0]} × {exps[1]} é somar o {exps[0]} exatamente {exps[1]} vezes:\n"
                f"• {repeticao} = {correto}."
            )
            return False, montar_socorro_final(explicacao, correto)

        if numero_erro == 1:
            if resp_exp == exps[0] + exps[1]:
                return False, (
                    f"💡 Dica (1/3): Opa! Você somou ({exps[0]} + {exps[1]} = {resp_exp}), "
                    f"mas aqui temos uma potência elevada a outro expoente fora dos parênteses.\n"
                    f"Nesse caso, nós MULTIPLICAMOS os expoentes!"
                )
            return False, (
                "💡 Dica (1/3): 3ª Propriedade — quando há um expoente dentro e outro fora dos parênteses, "
                "conservamos a base e MULTIPLICAMOS os expoentes."
            )

        return False, f"💡 Dica (2/3): Faça a multiplicação dos expoentes: {exps[0]} × {exps[1]} = ?"


# ==========================================
# PONTE API (PYTHON <-> HTML/JS)
# ==========================================

class Api:
    def __init__(self):
        self.fase1_exercicios = [
            {"base": "2", "expoente": 3, "tipo": "inteiro"},
            {"base": "5", "expoente": 0, "tipo": "inteiro"},
            {"base": "6", "expoente": 1, "tipo": "inteiro"},
            {"base": "10", "expoente": 3, "tipo": "inteiro"},
            {"base": "1/3", "expoente": 2, "tipo": "fracao"},
            {"base": "0,5", "expoente": 4, "tipo": "decimal"},
        ]

        self.fase2_exercicios = [
            {"regra": "multiplicacao", "base": "7", "expoentes": [5, 4], "visiveis": [5, 4]},
            {"regra": "divisao", "base": "8", "expoentes": [5, 4], "visiveis": [5, 4]},
            {"regra": "potencia_de_potencia", "base": "5", "expoentes": [2, 3], "visiveis": [2, 3]},
            {"regra": "multiplicacao", "base": "10", "expoentes": [9, 1, 3], "visiveis": [9, None, 3]},
            {"regra": "divisao", "base": "(0,6)", "expoentes": [10, 7], "visiveis": [10, 7]},
            {"regra": "potencia_de_potencia", "base": "13", "expoentes": [2, 6], "visiveis": [2, 6]},
        ]

        self.fase_atual = 1
        self.indice = 0
        self.erros = 0

    def iniciar_fase(self, numero_fase):
        self.fase_atual = numero_fase
        self.indice = 0
        self.erros = 0
        return self.obter_questao_atual()

    def obter_questao_atual(self):
        lista = self.fase1_exercicios if self.fase_atual == 1 else self.fase2_exercicios

        if self.indice >= len(lista):
            return {
                "finalizado": True,
                "fase": self.fase_atual,
                "total": len(lista),
            }

        item = lista[self.indice]

        if self.fase_atual == 1:
            return {
                "finalizado": False,
                "fase": 1,
                "numero": self.indice + 1,
                "total": len(lista),
                "base": formatar_base(item["base"], item["tipo"]),
                "expoente": item["expoente"],
            }

        return {
            "finalizado": False,
            "fase": 2,
            "numero": self.indice + 1,
            "total": len(lista),
            "regra": item["regra"],
            "base": item["base"],
            "visiveis": item["visiveis"],
        }

    def verificar_resposta(self, entrada):
        texto = entrada.strip()

        if self.fase_atual == 1:
            try:
                if not texto:
                    raise ValueError
                palpite = Fraction(texto.replace(",", "."))
            except (ValueError, ZeroDivisionError):
                if ("," in texto or "." in texto) and "/" in texto:
                    return {
                        "status": "invalido",
                        "mensagem": "⚠️ Escolha apenas um formato: só decimal com vírgula OU só fração com barra.",
                    }
                return {
                    "status": "invalido",
                    "mensagem": "⚠️ Ops! Digite apenas números válidos.",
                }

            item = self.fase1_exercicios[self.indice]
            acertou, mensagem = avaliar_fase1(
                item["base"], item["expoente"], item["tipo"], palpite, self.erros + 1
            )
        else:
            try:
                if not texto:
                    raise ValueError
                palpite_exp = int(texto)
            except ValueError:
                return {
                    "status": "invalido",
                    "mensagem": "⚠️ Ops! Digite apenas um número inteiro no campo do expoente.",
                }

            item = self.fase2_exercicios[self.indice]
            acertou, mensagem = avaliar_fase2(item, palpite_exp, self.erros + 1)

        if acertou:
            return {"status": "acerto", "mensagem": mensagem}
        else:
            self.erros += 1
            return {"status": "dica", "mensagem": mensagem}

    def proxima_questao(self):
        self.indice += 1
        self.erros = 0
        return self.obter_questao_atual()

    def reiniciar(self):
        self.indice = 0
        self.erros = 0
        return self.obter_questao_atual()


if __name__ == "__main__":
    api = Api()
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_html = os.path.join(pasta_atual, "index.html")

    webview.create_window(
        "A Conquista da Matemática — Módulo 1",
        url=caminho_html,
        js_api=api,
        width=600,
        height=700,
        min_size=(500, 600),
    )
    webview.start()
