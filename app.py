import json
import os
import random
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
        f"👉 Digite {resposta_final} para avançar! (Esta questão entrará na sua revisão no final.)"
    )


# ==========================================
# FUNÇÕES DE FORMATAÇÃO NUMÉRICA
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


# ==========================================
# GERADORES ALEATÓRIOS CONTROLADOS
# ==========================================

def gerar_questao_fase1(slot):
    if slot == 0:
        base = random.choice(["2", "3", "4", "5"])
        exp = random.choice([2, 3])
        return {"base": base, "expoente": exp, "tipo": "inteiro", "slot": slot}

    if slot == 1:
        base = str(random.randint(2, 20))
        return {"base": base, "expoente": 0, "tipo": "inteiro", "slot": slot}

    if slot == 2:
        base = str(random.randint(2, 25))
        return {"base": base, "expoente": 1, "tipo": "inteiro", "slot": slot}

    if slot == 3:
        exp = random.choice([2, 3, 4])
        return {"base": "10", "expoente": exp, "tipo": "inteiro", "slot": slot}

    if slot == 4:
        base = random.choice(["1/2", "1/3", "2/3", "1/4", "2/5", "3/4"])
        exp = random.choice([2, 3]) if base == "1/2" else 2
        return {"base": base, "expoente": exp, "tipo": "fracao", "slot": slot}

    base = random.choice(["0,2", "0,3", "0,4", "0,5", "1,1", "1,2"])
    exp = random.choice([2, 3]) if base in ("0,2", "0,5") else 2
    return {"base": base, "expoente": exp, "tipo": "decimal", "slot": slot}


def gerar_questao_fase2(slot):
    if slot == 0:
        base = random.choice(["2", "3", "5", "7", "9"])
        e1 = random.randint(2, 7)
        e2 = random.randint(2, 6)
        return {"regra": "multiplicacao", "base": base, "expoentes": [e1, e2], "visiveis": [e1, e2], "slot": slot}

    if slot == 1:
        base = random.choice(["4", "6", "7", "8", "10"])
        e1 = random.randint(5, 12)
        e2 = random.randint(2, e1 - 1)
        return {"regra": "divisao", "base": base, "expoentes": [e1, e2], "visiveis": [e1, e2], "slot": slot}

    if slot == 2:
        base = random.choice(["2", "3", "5", "6", "7"])
        e1 = random.randint(2, 5)
        e2 = random.randint(2, 4)
        return {"regra": "potencia_de_potencia", "base": base, "expoentes": [e1, e2], "visiveis": [e1, e2], "slot": slot}

    if slot == 3:
        base = random.choice(["2", "3", "5", "10"])
        e1 = random.randint(2, 9)
        e3 = random.randint(2, 6)
        return {"regra": "multiplicacao", "base": base, "expoentes": [e1, 1, e3], "visiveis": [e1, None, e3], "slot": slot}

    if slot == 4:
        base = random.choice(["(0,6)", "(0,5)", "(1/2)", "(2/3)"])
        e1 = random.randint(6, 12)
        e2 = random.randint(2, e1 - 2)
        return {"regra": "divisao", "base": base, "expoentes": [e1, e2], "visiveis": [e1, e2], "slot": slot}

    base = random.choice(["11", "13", "(0,4)", "(1/3)"])
    e1 = random.randint(2, 6)
    e2 = random.randint(2, 5)
    return {"regra": "potencia_de_potencia", "base": base, "expoentes": [e1, e2], "visiveis": [e1, e2], "slot": slot}


def gerar_questao_fase3(slot):
    if slot == 0:
        raiz = random.choice([2, 3, 4, 5, 6])
        return {"radicando": str(raiz * raiz), "raiz": str(raiz), "tipo": "inteiro", "subtipo": "basico", "slot": slot}

    if slot == 1:
        raiz = random.choice([7, 8, 9, 10, 11, 12])
        return {"radicando": str(raiz * raiz), "raiz": str(raiz), "tipo": "inteiro", "subtipo": "medio", "slot": slot}

    if slot == 2:
        raiz = random.choice([0, 1])
        return {"radicando": str(raiz), "raiz": str(raiz), "tipo": "inteiro", "subtipo": "especial", "slot": slot}

    if slot == 3:
        raiz = random.choice([20, 30, 40, 50, 60])
        return {"radicando": str(raiz * raiz), "raiz": str(raiz), "tipo": "inteiro", "subtipo": "centena", "slot": slot}

    if slot == 4:
        num, den = random.choice([(1, 2), (1, 3), (2, 3), (3, 4), (2, 5), (3, 5), (4, 5), (1, 4)])
        radicando = f"{num * num}/{den * den}"
        raiz = f"{num}/{den}"
        return {"radicando": radicando, "raiz": raiz, "tipo": "fracao", "subtipo": "fracao", "slot": slot}

    raiz_str = random.choice(["0,2", "0,3", "0,4", "0,5", "0,6", "0,7", "0,8", "0,9", "1,2"])
    raiz_frac = Fraction(raiz_str.replace(",", "."))
    rad_str = formatar_numero(raiz_frac ** 2, "decimal")
    return {"radicando": rad_str, "raiz": raiz_str, "tipo": "decimal", "subtipo": "decimal", "slot": slot}


def gerar_lista_fase(numero_fase):
    geradores = {1: gerar_questao_fase1, 2: gerar_questao_fase2, 3: gerar_questao_fase3}
    return [geradores[numero_fase](slot) for slot in range(6)]


# ==========================================
# MOTOR DA FASE 1 (POTÊNCIAS NA PRÁTICA)
# ==========================================

def gerar_passo_a_passo(base_frac, expoente, tipo):
    if tipo == "fracao":
        num_passos = " x ".join([str(base_frac.numerator)] * expoente)
        den_passos = " x ".join([str(base_frac.denominator)] * expoente)
        return (
            f"• Parte de cima (numerador): {num_passos}\n"
            f"• Parte de baixo (denominador): {den_passos}\n"
            f"• Agora junte os dois resultados no formato cima/baixo!"
        )

    base_txt = formatar_numero(base_frac, tipo)

    if expoente == 2:
        return f"• Basta multiplicar a base por ela mesma: {base_txt} x {base_txt} = ?"

    acumulado = base_frac
    linhas = []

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

    if resposta is not None and resposta == correta:
        return True, f"🎉 Mandou bem! {base_exib}^{expoente} é realmente {correta_txt}."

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

    if numero_erro == 1:
        passos = " x ".join([base_exib] * expoente)
        if resposta is not None and resposta == base_frac * expoente:
            resp_txt = formatar_numero(resposta, tipo)
            return False, (
                f"💡 Dica (1/3): Opa! Você fez {base_exib} x {expoente} = {resp_txt}.\n"
                f"Na potência, repetimos a base {expoente} vezes: {passos}."
            )

        if resposta is not None and resposta == base_frac + expoente:
            resp_txt = formatar_numero(resposta, tipo)
            return False, (
                f"💡 Dica (1/3): Opa! Você somou {base_exib} + {expoente} = {resp_txt}.\n"
                f"Na potência não somamos — multiplicamos a base por ela mesma {expoente} vezes: {passos}."
            )

        dica = f"💡 Dica (1/3): Calcule multiplicando a base por ela mesma: {passos}."
        if tipo == "fracao":
            dica += "\n(Multiplique o número de cima pelo de cima, e o de baixo pelo de baixo.)"
        return False, dica

    detalhes = gerar_passo_a_passo(base_frac, expoente, tipo)
    mensagem = f"💡 Dica (2/3): Vamos fazer juntos por partes!\n{detalhes}"

    if base_frac == 10:
        mensagem += f"\n✨ Truque da Base 10: escreva o número 1 seguido de {expoente} zeros!"

    return False, mensagem


# ==========================================
# MOTOR DA FASE 2 (PROPRIEDADES)
# ==========================================

def avaliar_fase2(item, resp_exp, numero_erro):
    regra = item["regra"]
    base = item["base"]
    exps = item["expoentes"]
    visiveis = item.get("visiveis", exps)

    if regra == "multiplicacao":
        correto = sum(exps)
        conta_txt = " + ".join(str(e) for e in exps)

        if resp_exp is not None and resp_exp == correto:
            return True, f"🎉 Exato! Conservamos a base {base} e somamos os expoentes: {conta_txt} = {correto}."

        if numero_erro >= 3:
            extra = f"Lembre-se que o {base} sozinho tem expoente invisível 1.\n" if None in visiveis else ""
            explicacao = f"{extra}Na multiplicação de mesma base, somamos os expoentes: {conta_txt} = {correto}."
            return False, montar_socorro_final(explicacao, correto)

        if numero_erro == 1:
            if resp_exp is not None and None in visiveis:
                soma_visiveis = sum(e for e in visiveis if e is not None)
                if resp_exp == soma_visiveis:
                    return False, (
                        f"💡 Dica (1/3): Quase lá! Você somou só os expoentes visíveis ({soma_visiveis}), "
                        f"mas esqueceu do expoente invisível!\n"
                        f"Quando o {base} aparece sozinho, qual é o expoente escondido dele?"
                    )

            if resp_exp is not None and len(exps) == 2 and resp_exp == exps[0] * exps[1]:
                return False, (
                    f"💡 Dica (1/3): Opa! Você multiplicou {exps[0]} × {exps[1]} = {resp_exp}.\n"
                    f"Na multiplicação de potências de mesma base, nós SOMAMOS os expoentes!"
                )

            return False, (
                "💡 Dica (1/3): 1ª Propriedade — quando potências de mesma base se multiplicam, "
                "conservamos a base e SOMAMOS os expoentes."
            )

        if None in visiveis:
            return False, (
                f"💡 Dica (2/3): O {base} sozinho equivale a {base}¹ (expoente 1).\n"
                f"Agora some os três expoentes: {conta_txt} = ?"
            )
        return False, f"💡 Dica (2/3): Faça a soma direta dos expoentes: {conta_txt} = ?"

    if regra == "divisao":
        correto = exps[0] - exps[1]

        if resp_exp is not None and resp_exp == correto:
            return True, f"🎉 Perfeito! Na divisão de mesma base, subtraímos: {exps[0]} - {exps[1]} = {correto}."

        if numero_erro >= 3:
            explicacao = f"Na divisão de mesma base, subtraímos o segundo expoente do primeiro: {exps[0]} - {exps[1]} = {correto}."
            return False, montar_socorro_final(explicacao, correto)

        if numero_erro == 1:
            if resp_exp is not None and resp_exp == exps[0] + exps[1]:
                return False, (
                    f"💡 Dica (1/3): Opa! Você somou ({exps[0]} + {exps[1]} = {resp_exp}), mas a conta é uma DIVISÃO (:).\n"
                    f"Na divisão de potências de mesma base, nós SUBTRAÍMOS os expoentes!"
                )
            return False, (
                "💡 Dica (1/3): 2ª Propriedade — quando potências de mesma base se dividem, "
                "conservamos a base e SUBTRAÍMOS os expoentes."
            )

        return False, f"💡 Dica (2/3): Faça a subtração dos expoentes: {exps[0]} - {exps[1]} = ?"

    if regra == "potencia_de_potencia":
        correto = exps[0] * exps[1]

        if resp_exp is not None and resp_exp == correto:
            return True, f"🎉 Show! Na potência de potência, multiplicamos os expoentes: {exps[0]} × {exps[1]} = {correto}."

        if numero_erro >= 3:
            repeticao = " + ".join([str(exps[0])] * exps[1])
            explicacao = (
                f"Multiplicar {exps[0]} × {exps[1]} é somar o {exps[0]} exatamente {exps[1]} vezes:\n"
                f"• {repeticao} = {correto}."
            )
            return False, montar_socorro_final(explicacao, correto)

        if numero_erro == 1:
            if resp_exp is not None and resp_exp == exps[0] + exps[1]:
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
# MOTOR DA FASE 3 (RAIZ QUADRADA EXATA)
# ==========================================

def avaliar_fase3(item, resposta, numero_erro):
    rad_str = item["radicando"]
    raiz_str = item["raiz"]
    subtipo = item["subtipo"]

    rad_frac = Fraction(rad_str.replace(",", "."))
    correta_frac = Fraction(raiz_str.replace(",", "."))

    if resposta is not None and resposta == correta_frac:
        return True, f"🎉 Isso aí! √{rad_str} = {raiz_str}, pois {raiz_str} × {raiz_str} = {rad_str}."

    if numero_erro >= 3:
        if subtipo == "fracao":
            num_rad, den_rad = rad_str.split("/")
            num_r, den_r = raiz_str.split("/")
            explicacao = (
                f"• Raiz de cima: √{num_rad} = {num_r} | Raiz de baixo: √{den_rad} = {den_r}\n"
                f"• Juntando os dois, o resultado é {raiz_str}."
            )
        elif subtipo == "decimal":
            sem_virgula = int(rad_frac * 100)
            raiz_int = int(correta_frac * 10)
            explicacao = (
                f"• Sem a vírgula: √{sem_virgula} = {raiz_int}. Com metade das casas decimais (1 casa): {raiz_str}.\n"
                f"• Prova real: {raiz_str} × {raiz_str} = {rad_str}."
            )
        elif subtipo == "centena":
            frente_rad = int(rad_str) // 100
            frente_r = int(raiz_str) // 10
            explicacao = (
                f"• Raiz da frente: √{frente_rad} = {frente_r}. Os dois zeros (00) viram um zero (0): {raiz_str}.\n"
                f"• Prova real: {raiz_str} × {raiz_str} = {rad_str}."
            )
        else:
            explicacao = f"Como {raiz_str} × {raiz_str} = {rad_str}, a raiz quadrada exata de {rad_str} é {raiz_str}."
        return False, montar_socorro_final(explicacao, raiz_str)

    if subtipo == "especial":
        if numero_erro == 1:
            return False, f"💡 Dica (1/3): Sem pegadinha! Qual número multiplicado por ele mesmo dá {rad_str}?"
        return False, f"💡 Dica (2/3): Teste com o próprio {rad_str}: quanto é {rad_str} × {rad_str}?"

    if numero_erro == 1:
        if resposta is not None and rad_frac > 4 and resposta * 2 == rad_frac:
            resp_txt = formatar_numero(resposta, item["tipo"])
            return False, (
                f"💡 Dica (1/3): Opa! Você dividiu {rad_str} por 2 ({resp_txt}).\n"
                f"Raiz quadrada NÃO é metade! Procure qual número multiplicado por ELE MESMO dá {rad_str}."
            )

        if subtipo == "fracao":
            return False, (
                "💡 Dica (1/3): Na raiz de fração, faça separado!\n"
                "Tire a raiz quadrada do número de cima e a raiz do número de baixo."
            )

        if subtipo == "decimal":
            return False, (
                "💡 Dica (1/3): Esqueça a vírgula por um segundo e tire a raiz do número inteiro.\n"
                "Depois, devolva a vírgula deixando metade das casas decimais!"
            )

        if subtipo == "centena":
            return False, (
                "💡 Dica (1/3): Tire primeiro a raiz do número antes dos zeros.\n"
                "Depois, lembre-se que dois zeros (00) viram apenas um zero (0) na resposta."
            )

        return False, f"💡 Dica (1/3): Pense ao contrário da potência: qual número vezes ele mesmo (? × ?) dá {rad_str}?"

    if subtipo == "fracao":
        num_rad, den_rad = rad_str.split("/")
        return False, (
            f"💡 Dica (2/3): Vamos por partes!\n"
            f"• Cima: qual número × ele mesmo dá {num_rad}? | Baixo: qual número × ele mesmo dá {den_rad}?\n"
            f"• Digite no formato cima/baixo!"
        )

    if subtipo == "decimal":
        sem_virgula = int(rad_frac * 100)
        raiz_int = int(correta_frac * 10)
        return False, (
            f"💡 Dica (2/3): Sem a vírgula, √{sem_virgula} = {raiz_int}.\n"
            f"Como {rad_str} tem 2 casas decimais, a resposta tem 1 casa. Como fica {raiz_int} com 1 casa decimal?"
        )

    if subtipo == "centena":
        frente_rad = int(rad_str) // 100
        frente_r = int(raiz_str) // 10
        return False, (
            f"💡 Dica (2/3): A raiz da frente é √{frente_rad} = {frente_r}.\n"
            f"Agora junte o {frente_r} com apenas UM zero no final. Qual número forma?"
        )

    correta_int = int(raiz_str)
    abaixo = correta_int - 1
    acima = correta_int + 1
    return False, (
        f"💡 Dica (2/3): Vamos cercar o resultado!\n"
        f"• {abaixo} × {abaixo} = {abaixo * abaixo} (menor) | {acima} × {acima} = {acima * acima} (passou!)\n"
        f"Qual número está exatamente entre {abaixo} e {acima}?"
    )


# ==========================================
# PONTE API + PERSISTÊNCIA EM JSON
# ==========================================

class Api:
    def __init__(self):
        self.fase_atual = 1
        pasta_atual = os.path.dirname(os.path.abspath(__file__))
        self.caminho_progresso = os.path.join(pasta_atual, "progresso.json")
        self.estados = self._carregar_progresso()

    def _criar_estado_novo(self, numero_fase):
        return {
            "exercicios": gerar_lista_fase(numero_fase),
            "indice": 0,
            "erros": 0,
            "ultima_resposta": None,
            "acertos_sem_socorro": 0,
            "para_revisar": [],
            "modo_revisao": False,
            "acertou_atual": False,
            "iniciada": False,
            "viu_setup": False,
        }

    def _carregar_progresso(self):
        estados = {num: self._criar_estado_novo(num) for num in (1, 2, 3)}
        if not os.path.exists(self.caminho_progresso):
            return estados
        try:
            with open(self.caminho_progresso, "r", encoding="utf-8") as f:
                salvos = json.load(f)
            for num in (1, 2, 3):
                chave = str(num)
                if chave in salvos and isinstance(salvos[chave], dict):
                    estados[num].update(salvos[chave])
        except (OSError, json.JSONDecodeError, TypeError):
            pass
        return estados

    def _salvar_progresso(self):
        try:
            with open(self.caminho_progresso, "w", encoding="utf-8") as f:
                json.dump(self.estados, f, ensure_ascii=False, indent=2)
        except OSError:
            pass

    def obter_resumo_menu(self):
        resumo = {}
        for num in (1, 2, 3):
            est = self.estados[num]
            total = len(est["exercicios"])
            concluidas = est["indice"] + (1 if est["acertou_atual"] else 0)

            if not est["iniciada"]:
                texto = "Pronto para começar"
            elif concluidas >= total:
                texto = f"Concluída ({est['acertos_sem_socorro']}/{total} sem dica final)"
            else:
                prefixo = "Revisão" if est["modo_revisao"] else "Em andamento"
                texto = f"{prefixo}: Questão {concluidas + 1} de {total}"
            resumo[str(num)] = texto
        return resumo

    def abrir_fase(self, numero_fase):
        self.fase_atual = numero_fase
        est = self.estados[numero_fase]
        est["iniciada"] = True

        if est["acertou_atual"]:
            est["indice"] += 1
            est["erros"] = 0
            est["ultima_resposta"] = None
            est["acertou_atual"] = False

        self._salvar_progresso()

        if not est["viu_setup"] and est["indice"] == 0 and not est["modo_revisao"]:
            return {"mostrar_setup": True, "fase": numero_fase}

        return self.obter_questao_atual()

    def confirmar_setup(self):
        est = self.estados[self.fase_atual]
        est["viu_setup"] = True
        self._salvar_progresso()
        return self.obter_questao_atual()

    def obter_questao_atual(self):
        est = self.estados[self.fase_atual]
        lista = est["exercicios"]

        if est["indice"] >= len(lista):
            return {
                "finalizado": True,
                "fase": self.fase_atual,
                "total": len(lista),
                "acertos_sem_socorro": est["acertos_sem_socorro"],
                "qtd_revisar": len(est["para_revisar"]),
                "modo_revisao": est["modo_revisao"],
            }

        item = lista[est["indice"]]
        base_payload = {
            "finalizado": False,
            "fase": self.fase_atual,
            "numero": est["indice"] + 1,
            "total": len(lista),
            "modo_revisao": est["modo_revisao"],
            "erros": est["erros"],
        }

        if self.fase_atual == 1:
            base_payload["base"] = formatar_base(item["base"], item["tipo"])
            base_payload["expoente"] = item["expoente"]
        elif self.fase_atual == 2:
            base_payload["regra"] = item["regra"]
            base_payload["base"] = item["base"]
            base_payload["visiveis"] = item["visiveis"]
        else:
            base_payload["radicando"] = item["radicando"]
            base_payload["tipo"] = item["tipo"]

        return base_payload

    def pedir_dica(self):
        est = self.estados[self.fase_atual]
        if est["acertou_atual"] or est["indice"] >= len(est["exercicios"]):
            return {"status": "invalido", "mensagem": "Esta questão já foi concluída!"}

        est["erros"] += 1
        item = est["exercicios"][est["indice"]]

        if self.fase_atual == 1:
            _, mensagem = avaliar_fase1(item["base"], item["expoente"], item["tipo"], None, est["erros"])
        elif self.fase_atual == 2:
            _, mensagem = avaliar_fase2(item, None, est["erros"])
        else:
            _, mensagem = avaliar_fase3(item, None, est["erros"])

        self._salvar_progresso()
        return {"status": "dica", "mensagem": mensagem, "erros": est["erros"]}

    def verificar_resposta(self, entrada):
        est = self.estados[self.fase_atual]
        texto = "".join(entrada.split())

        if texto and texto == est["ultima_resposta"]:
            return {
                "status": "invalido",
                "mensagem": "⚠️ Você acabou de tentar essa mesma resposta. Digite um valor diferente para não gastar dicas!",
            }

        if self.fase_atual in (1, 3):
            try:
                if not texto:
                    raise ValueError
                palpite = Fraction(texto.replace(",", "."))
                if self.fase_atual == 3 and palpite < 0:
                    return {
                        "status": "invalido",
                        "mensagem": "⚠️ Nesta fase trabalhamos apenas com raízes exatas não negativas (0 ou maiores).",
                    }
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

            item = est["exercicios"][est["indice"]]
            if self.fase_atual == 1:
                acertou, mensagem = avaliar_fase1(
                    item["base"], item["expoente"], item["tipo"], palpite, est["erros"] + 1
                )
            else:
                acertou, mensagem = avaliar_fase3(item, palpite, est["erros"] + 1)
        else:
            try:
                if not texto:
                    raise ValueError
                palpite_exp = int(texto)
            except ValueError:
                if "^" in texto:
                    return {
                        "status": "invalido",
                        "mensagem": "⚠️ A base azul já está preenchida! Digite apenas o novo expoente (ex.: 7).",
                    }
                return {
                    "status": "invalido",
                    "mensagem": "⚠️ Ops! Digite apenas um número inteiro no campo do expoente.",
                }

            item = est["exercicios"][est["indice"]]
            acertou, mensagem = avaliar_fase2(item, palpite_exp, est["erros"] + 1)

        if acertou:
            if not est["acertou_atual"]:
                est["acertou_atual"] = True
                if est["erros"] < 3:
                    est["acertos_sem_socorro"] += 1
                else:
                    est["para_revisar"].append(item)
            self._salvar_progresso()
            return {"status": "acerto", "mensagem": mensagem, "erros": est["erros"]}
        else:
            est["ultima_resposta"] = texto
            est["erros"] += 1
            self._salvar_progresso()
            return {"status": "dica", "mensagem": mensagem, "erros": est["erros"]}

    def trocar_questao_atual(self):
        est = self.estados[self.fase_atual]
        atual = est["exercicios"][est["indice"]]
        slot = atual["slot"]

        if self.fase_atual == 3 and slot == 2:
            novo_val = "1" if atual["radicando"] == "0" else "0"
            nova = {
                "radicando": novo_val,
                "raiz": novo_val,
                "tipo": "inteiro",
                "subtipo": "especial",
                "slot": 2,
            }
        else:
            geradores = {1: gerar_questao_fase1, 2: gerar_questao_fase2, 3: gerar_questao_fase3}
            gerador = geradores[self.fase_atual]
            nova = gerador(slot)
            for _ in range(5):
                if nova != atual:
                    break
                nova = gerador(slot)

        est["exercicios"][est["indice"]] = nova
        est["erros"] = 0
        est["ultima_resposta"] = None
        est["acertou_atual"] = False
        self._salvar_progresso()
        return self.obter_questao_atual()

    def proxima_questao(self):
        est = self.estados[self.fase_atual]
        est["indice"] += 1
        est["erros"] = 0
        est["ultima_resposta"] = None
        est["acertou_atual"] = False
        self._salvar_progresso()
        return self.obter_questao_atual()

    def iniciar_revisao(self):
        est = self.estados[self.fase_atual]
        est["exercicios"] = list(est["para_revisar"])
        est["para_revisar"] = []
        est["indice"] = 0
        est["erros"] = 0
        est["ultima_resposta"] = None
        est["acertos_sem_socorro"] = 0
        est["modo_revisao"] = True
        est["acertou_atual"] = False
        self._salvar_progresso()
        return self.obter_questao_atual()

    def reiniciar_novos_exercicios(self):
        self.estados[self.fase_atual] = self._criar_estado_novo(self.fase_atual)
        self.estados[self.fase_atual]["iniciada"] = True
        self.estados[self.fase_atual]["viu_setup"] = True
        self._salvar_progresso()
        return self.obter_questao_atual()


if __name__ == "__main__":
    api = Api()
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_html = os.path.join(pasta_atual, "index.html")

    webview.create_window(
        "Módulo 1: Potências e Raízes — A Conquista da Matemática",
        url=caminho_html,
        js_api=api,
        width=620,
        height=780,
        min_size=(520, 660),
    )
    webview.start()
