import random
from fractions import Fraction
from decimal import Decimal


def _socorro_final(explicacao, resposta_final):
    return (
        f"🔓 Dica Final (3/3): Sem problemas, vamos destravar juntos!\n"
        f"{explicacao}\n"
        f"👉 Digite {resposta_final} para avançar! (Esta questão entrará na sua revisão no final.)"
    )


def _formatar_valor(valor, tipo):
    if tipo == "fracao":
        if valor.denominator == 1:
            return str(valor.numerator)
        return f"{valor.numerator}/{valor.denominator}"

    if tipo == "decimal":
        dec = Decimal(valor.numerator) / Decimal(valor.denominator)
        return format(dec.normalize(), "f").replace(".", ",")

    return str(valor.numerator)


# ==========================================
# GERADORES — FASE 0A (INTEIROS)
# ==========================================

def gerar_questao_0a(slot):
    if slot == 0:  # Tabuada básica (2 a 5)
        a, b = random.choice([(2, 3), (2, 4), (2, 5), (3, 4), (3, 5), (4, 5), (3, 6), (4, 6)])
        return {"fatores": [a, b], "subtipo": "basica", "slot": slot}

    if slot == 1:  # Tabuada desafiadora (6 a 9)
        a, b = random.choice([(6, 7), (6, 8), (6, 9), (7, 8), (7, 9), (8, 9)])
        return {"fatores": [a, b], "subtipo": "tabuada", "slot": slot}

    if slot == 2:  # Casos especiais (x0 e x1)
        a = random.randint(2, 20)
        b = random.choice([0, 1])
        return {"fatores": [a, b], "subtipo": "especial", "slot": slot}

    if slot == 3:  # Atalho do 10 e do 100
        a = random.choice([4, 7, 9, 12, 15, 23])
        b = random.choice([10, 100])
        return {"fatores": [a, b], "subtipo": "dez_cem", "slot": slot}

    if slot == 4:  # Número x ele mesmo (ponte para quadrados e raízes)
        n = random.choice([3, 4, 5, 6, 7, 8, 9, 11, 12])
        return {"fatores": [n, n], "subtipo": "quadrado", "slot": slot}

    # slot == 5: Multiplicação em cadeia (ponte para potências)
    fatores = random.choice([[2, 2, 2], [2, 2, 3], [2, 3, 2], [3, 3, 2], [2, 2, 5], [3, 2, 4]])
    return {"fatores": fatores, "subtipo": "cadeia", "slot": slot}


# ==========================================
# GERADORES — FASE 0B (FRAÇÕES E DECIMAIS)
# ==========================================

def gerar_questao_0b(slot):
    if slot == 0:  # Fração x Inteiro
        a, b = random.choice([("1/2", "3"), ("2/5", "2"), ("1/4", "3"), ("1/3", "2"), ("3/7", "2"), ("2/9", "4")])
        return {"a": a, "b": b, "tipo": "fracao", "subtipo": "fracao_inteiro", "slot": slot}

    if slot == 1:  # Fração x Fração
        a, b = random.choice([("1/2", "1/3"), ("1/2", "1/4"), ("2/3", "1/5"), ("1/3", "2/5"), ("3/4", "1/2")])
        return {"a": a, "b": b, "tipo": "fracao", "subtipo": "fracao_fracao", "slot": slot}

    if slot == 2:  # Fração x ela mesma (ponte para potência de fração)
        f = random.choice(["1/2", "1/3", "2/3", "1/4", "3/4", "2/5"])
        return {"a": f, "b": f, "tipo": "fracao", "subtipo": "fracao_fracao", "slot": slot}

    if slot == 3:  # Decimal x Inteiro
        a, b = random.choice([("0,2", "3"), ("0,3", "4"), ("0,4", "2"), ("0,5", "3"), ("1,2", "2"), ("1,5", "3")])
        return {"a": a, "b": b, "tipo": "decimal", "subtipo": "decimal_inteiro", "slot": slot}

    if slot == 4:  # Decimal x 10 (atalho da vírgula)
        a = random.choice(["0,4", "0,7", "1,5", "2,3", "0,25", "1,35", "3,8"])
        return {"a": a, "b": "10", "tipo": "decimal", "subtipo": "decimal_dez", "slot": slot}

    # slot == 5: Decimal x Decimal (ponte para potência de decimal)
    a, b = random.choice([("0,2", "0,2"), ("0,3", "0,3"), ("0,5", "0,5"), ("0,4", "0,2"), ("0,3", "0,4")])
    return {"a": a, "b": b, "tipo": "decimal", "subtipo": "decimal_decimal", "slot": slot}


# ==========================================
# EXIBIÇÃO PARA A TELA
# ==========================================

def formatar_payload_0a(item):
    fatores = item["fatores"]
    subtipo = item["subtipo"]
    expressao = " × ".join(str(x) for x in fatores)

    if subtipo == "cadeia":
        legenda = "Faça em duas etapas: multiplique os dois primeiros e depois pelo terceiro."
    elif subtipo == "dez_cem":
        legenda = f"Atalho dos zeros: multiplicar por {fatores[1]}."
    elif subtipo == "quadrado":
        legenda = f"Número vezes ele mesmo ({fatores[0]} grupos de {fatores[0]})."
    else:
        legenda = f"Pense em pacotes iguais: {fatores[0]} pacotes com {fatores[1]} unidades cada."

    return expressao, legenda


def formatar_payload_0b(item):
    expressao = f"{item['a']} × {item['b']}"
    subtipo = item["subtipo"]

    if subtipo == "fracao_inteiro":
        legenda = "Fração × Inteiro: multiplique só a parte de cima e mantenha a de baixo."
    elif subtipo == "fracao_fracao":
        legenda = "Fração × Fração: multiplique reto (cima × cima e baixo × baixo)."
    elif subtipo == "decimal_dez":
        legenda = "Atalho do 10: multiplicar por 10 empurra a vírgula 1 casa para a direita."
    else:
        legenda = "Multiplique sem a vírgula primeiro e depois devolva o total de casas decimais."

    return expressao, legenda


# ==========================================
# MOTOR DA FASE 0A (INTEIROS)
# ==========================================

def avaliar_fase0a(item, resposta, numero_erro):
    fatores = item["fatores"]
    subtipo = item["subtipo"]
    expr = " × ".join(str(x) for x in fatores)

    correta = 1
    for x in fatores:
        correta *= x

    if resposta is not None and resposta == Fraction(correta):
        return True, f"🎉 Mandou bem! {expr} = {correta}."

    # Nível 3: Socorro final
    if numero_erro >= 3:
        if subtipo == "cadeia":
            parcial = fatores[0] * fatores[1]
            explicacao = (
                f"• 1º passo: {fatores[0]} × {fatores[1]} = {parcial}\n"
                f"• 2º passo: {parcial} × {fatores[2]} = {correta}."
            )
        elif subtipo == "especial":
            if fatores[1] == 0:
                explicacao = f"Qualquer número multiplicado por 0 resulta em 0 (zero pacotes de {fatores[0]})."
            else:
                explicacao = f"Qualquer número multiplicado por 1 continua igual (1 pacote de {fatores[0]} = {fatores[0]})."
        elif subtipo == "dez_cem":
            zeros = "0" if fatores[1] == 10 else "00"
            explicacao = f"Basta repetir {fatores[0]} e colar '{zeros}' no final: {correta}."
        else:
            a, b = fatores[0], fatores[1]
            if a <= 6:
                soma = " + ".join([str(b)] * a)
                explicacao = f"Multiplicar {a} × {b} é somar {b} exatamente {a} vezes: {soma} = {correta}."
            else:
                explicacao = f"Usando a âncora do 5: ({a} × 5 = {a * 5}) + ({a} × {b - 5} = {a * (b - 5)}) = {correta}."
        return False, _socorro_final(explicacao, correta)

    # Subtipo: Cadeia (3 fatores)
    if subtipo == "cadeia":
        a, b, c = fatores
        parcial = a * b
        if numero_erro == 1:
            if resposta is not None and resposta == Fraction(a + b + c):
                return False, (
                    f"💡 Dica (1/3): Opa! Você somou {a} + {b} + {c} = {a + b + c}.\n"
                    f"Aqui é multiplicação! Faça primeiro {a} × {b} e depois multiplique o resultado por {c}."
                )
            return False, f"💡 Dica (1/3): Faça em duas etapas — primeiro calcule {a} × {b}, depois multiplique esse resultado por {c}."
        return False, (
            f"💡 Dica (2/3): Vamos por partes!\n"
            f"• 1º passo: {a} × {b} = {parcial}\n"
            f"• Agora falta só o 2º passo: quanto é {parcial} × {c}?"
        )

    a, b = fatores[0], fatores[1]

    # Subtipo: Especiais (x0 e x1)
    if subtipo == "especial":
        if numero_erro == 1:
            if b == 0:
                return False, f"💡 Dica (1/3): Pense em pacotes — se você tem 0 pacotes de {a}, com quantas unidades você fica?"
            return False, f"💡 Dica (1/3): Multiplicar por 1 significa pegar apenas 1 pacote de {a}. O valor muda?"
        if b == 0:
            return False, f"💡 Dica (2/3): Regra de ouro — qualquer número vezes 0 sempre dá 0. Qual é o resultado de {a} × 0?"
        return False, f"💡 Dica (2/3): Regra de ouro — qualquer número vezes 1 é sempre ele mesmo. Qual é o resultado de {a} × 1?"

    # Subtipo: Atalho 10 e 100
    if subtipo == "dez_cem":
        qtd_zeros = 1 if b == 10 else 2
        if numero_erro == 1:
            if resposta is not None and resposta == Fraction(a + b):
                return False, f"💡 Dica (1/3): Opa! Você somou {a} + {b}. Na multiplicação por {b}, basta colar os zeros no final do {a}!"
            return False, f"💡 Dica (1/3): Atalho rápido — repita o número {a} e adicione os zeros do {b} à direita dele."
        return False, f"💡 Dica (2/3): O número {b} tem {qtd_zeros} zero(s). Escreva {a} seguido de {qtd_zeros} zero(s): qual número forma?"

    # Subtipos: Básica, Tabuada e Quadrado
    if numero_erro == 1:
        if resposta is not None:
            if resposta == Fraction(a + b):
                return False, (
                    f"💡 Dica (1/3): Opa! Você somou {a} + {b} = {a + b}.\n"
                    f"Na multiplicação nós repetimos pacotes iguais: {a} pacotes de {b}."
                )
            if resposta == Fraction(correta - a):
                return False, (
                    f"💡 Dica (1/3): Quase lá! {int(resposta)} é {a} × {b - 1}.\n"
                    f"Para chegar em {a} × {b}, basta somar mais um {a}: quanto é {int(resposta)} + {a}?"
                )
            if resposta == Fraction(correta + a):
                return False, (
                    f"💡 Dica (1/3): Passou por apenas um pacote! {int(resposta)} é {a} × {b + 1}.\n"
                    f"Para voltar para {a} × {b}, tire um {a}: quanto é {int(resposta)} - {a}?"
                )
            if resposta == Fraction(correta - b):
                return False, (
                    f"💡 Dica (1/3): Quase lá! {int(resposta)} é {a - 1} × {b}.\n"
                    f"Para chegar em {a} × {b}, basta somar mais um {b}: quanto é {int(resposta)} + {b}?"
                )
            if resposta == Fraction(correta + b):
                return False, (
                    f"💡 Dica (1/3): Passou por apenas um pacote! {int(resposta)} é {a + 1} × {b}.\n"
                    f"Para voltar para {a} × {b}, tire um {b}: quanto é {int(resposta)} - {b}?"
                )
        return False, f"💡 Dica (1/3): Pense em pacotes iguais — {a} × {b} significa somar {b} exatamente {a} vezes."

    # Nível 2: Quebra guiada (soma repetida para pequenos, âncora do 5 para maiores)
    if a <= 5:
        parcial = (a - 1) * b
        soma_parcial = " + ".join([str(b)] * (a - 1))
        return False, (
            f"💡 Dica (2/3): Vamos somar juntos!\n"
            f"• {soma_parcial} = {parcial}\n"
            f"• Falta só o último pacote: quanto é {parcial} + {b}?"
        )

    parte1 = a * 5
    resto = b - 5
    parte2 = a * resto
    return False, (
        f"💡 Dica (2/3): Vamos quebrar {a} × {b} usando a tabuada fácil do 5!\n"
        f"• {a} × 5 = {parte1} | {a} × {resto} = {parte2}\n"
        f"• Agora some os dois pedaços: {parte1} + {parte2} = ?"
    )


# ==========================================
# MOTOR DA FASE 0B (FRAÇÕES E DECIMAIS)
# ==========================================

def avaliar_fase0b(item, resposta, numero_erro):
    a_str = item["a"]
    b_str = item["b"]
    tipo = item["tipo"]
    subtipo = item["subtipo"]

    a_frac = Fraction(a_str.replace(",", "."))
    b_frac = Fraction(b_str.replace(",", "."))
    correta = a_frac * b_frac
    correta_txt = _formatar_valor(correta, tipo)

    if resposta is not None and resposta == correta:
        return True, f"🎉 Perfeito! {a_str} × {b_str} = {correta_txt}."

    # ---- FRAÇÕES ----
    if tipo == "fracao":
        num_a, den_a = a_frac.numerator, a_frac.denominator
        num_b, den_b = b_frac.numerator, b_frac.denominator

        if numero_erro >= 3:
            if subtipo == "fracao_inteiro":
                explicacao = (
                    f"• Multiplicamos só a parte de cima: {num_a} × {num_b} = {num_a * num_b}\n"
                    f"• A parte de baixo continua igual ({den_a}). Resultado: {correta_txt}."
                )
            else:
                explicacao = (
                    f"• Cima × cima: {num_a} × {num_b} = {num_a * num_b}\n"
                    f"• Baixo × baixo: {den_a} × {den_b} = {den_a * den_b}. Resultado: {correta_txt}."
                )
            return False, _socorro_final(explicacao, correta_txt)

        if numero_erro == 1:
            if subtipo == "fracao_inteiro":
                if resposta is not None and resposta == a_frac:
                    return False, (
                        f"💡 Dica (1/3): Opa! Você multiplicou em cima E embaixo por {b_str} — assim a fração não muda!\n"
                        f"Multiplique apenas a parte de cima ({num_a} × {b_str}) e repita o {den_a} embaixo."
                    )
                return False, (
                    f"💡 Dica (1/3): O inteiro {b_str} tem um '1' invisível embaixo ({b_str}/1).\n"
                    f"Multiplique só a parte de cima por {b_str} e mantenha a parte de baixo ({den_a}) igual!"
                )
            return False, (
                "💡 Dica (1/3): Multiplicar frações é mais fácil do que parece — vai reto!\n"
                "Multiplique o número de cima pelo de cima, e o de baixo pelo de baixo."
            )

        # Nível 2 (frações)
        if subtipo == "fracao_inteiro":
            return False, (
                f"💡 Dica (2/3): Vamos por partes!\n"
                f"• Parte de cima: quanto é {num_a} × {num_b}?\n"
                f"• Parte de baixo: continua {den_a}. Digite no formato cima/{den_a}!"
            )
        return False, (
            f"💡 Dica (2/3): Vamos por partes!\n"
            f"• Cima: {num_a} × {num_b} = ? | Baixo: {den_a} × {den_b} = ?\n"
            f"• Junte os dois resultados no formato cima/baixo!"
        )

    # ---- DECIMAIS ----
    if subtipo == "decimal_dez":
        if numero_erro >= 3:
            explicacao = f"Empurrando a vírgula de {a_str} exatamente 1 casa para a direita, obtemos {correta_txt}."
            return False, _socorro_final(explicacao, correta_txt)
        if numero_erro == 1:
            return False, (
                f"💡 Dica (1/3): Não precisa armar conta! Multiplicar por 10 apenas empurra a vírgula de {a_str} "
                f"1 casa para a direita."
            )
        return False, f"💡 Dica (2/3): Olhe para {a_str} e desloque a vírgula 1 posição para a direita. Que número aparece?"

    casas_a = len(a_str.split(",")[1]) if "," in a_str else 0
    casas_b = len(b_str.split(",")[1]) if "," in b_str else 0
    total_casas = casas_a + casas_b
    int_a = int(a_str.replace(",", ""))
    int_b = int(b_str.replace(",", ""))
    prod_int = int_a * int_b

    if numero_erro >= 3:
        explicacao = (
            f"• Sem vírgula: {int_a} × {int_b} = {prod_int}\n"
            f"• Devolvendo {total_casas} casa(s) decimal(is), chegamos em {correta_txt}."
        )
        return False, _socorro_final(explicacao, correta_txt)

    if numero_erro == 1:
        if resposta is not None and resposta == Fraction(prod_int):
            return False, (
                f"💡 Dica (1/3): Quase lá! A conta {int_a} × {int_b} = {prod_int} está certa, "
                f"mas faltou devolver a vírgula!\n"
                f"Conte o total de casas depois da vírgula em {a_str} e {b_str} ({total_casas} casa(s))."
            )
        return False, (
            f"💡 Dica (1/3): Esqueça a vírgula por um segundo e faça {int_a} × {int_b}.\n"
            f"Depois, devolva a vírgula deixando {total_casas} casa(s) decimal(is) no resultado!"
        )

    return False, (
        f"💡 Dica (2/3): Sem a vírgula, {int_a} × {int_b} = {prod_int}.\n"
        f"Como temos {total_casas} casa(s) decimal(is) no total, como fica o número {prod_int} com a vírgula devolvida?"
    )
