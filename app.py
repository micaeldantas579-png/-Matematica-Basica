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
# GERADORES ALEATÓRIOS CONTROLADOS
# ==========================================

def gerar_questao_fase1(slot):
    """Gera uma questão amigável para cada um dos 6 tipos da Fase 1."""
    if slot == 0:  # Inteiro comum
        base = random.choice(["2", "3", "4", "5"])
        exp = random.choice([2, 3])
        return {"base": base, "expoente": exp, "tipo": "inteiro", "slot": slot}

    if slot == 1:  # Expoente 0
        base = str(random.randint(2, 20))
        return {"base": base, "expoente": 0, "tipo": "inteiro", "slot": slot}

    if slot == 2:  # Expoente 1
        base = str(random.randint(2, 25))
        return {"base": base, "expoente": 1, "tipo": "inteiro", "slot": slot}

    if slot == 3:  # Base 10
        exp = random.choice([2, 3, 4])
        return {"base": "10", "expoente": exp, "tipo": "inteiro", "slot": slot}

    if slot == 4:  # Fração
        base = random.choice(["1/2", "1/3", "2/3", "1/4", "2/5", "3/4"])
        exp = random.choice([2, 3]) if base == "1/2" else 2
        return {"base": base, "expoente": exp, "tipo": "fracao", "slot": slot}

    # slot == 5: Decimal
    base = random.choice(["0,2", "0,3", "0,4", "0,5", "1,1", "1,2"])
    exp = random.choice([2, 3]) if base in ("0,2", "0,5") else 2
    return {"base": base, "expoente": exp, "tipo": "decimal", "slot": slot}


def gerar_questao_fase2(slot):
    """Gera uma questão amigável para cada um dos 6 tipos da Fase 2."""
    if slot == 0:  # 1ª Propriedade: Multiplicação (2 fatores)
        base = random.choice(["2", "3", "5", "7", "9"])
        e1 = random.randint(2, 7)
        e2 = random.randint(2, 6)
        return {"regra": "multiplicacao", "base": base, "expoentes": [e1, e2], "visiveis": [e1, e2], "slot": slot}

    if slot == 1:  # 2ª Propriedade: Divisão (inteiros)
        base = random.choice(["4", "6", "7", "8", "10"])
        e1 = random.randint(5, 12)
        e2 = random.randint(2, e1 - 1)
        return {"regra": "divisao", "base": base, "expoentes": [e1, e2], "visiveis": [e1, e2], "slot": slot}

    if slot == 2:  # 3ª Propriedade: Potência de potência
        base = random.choice(["2", "3", "5", "6", "7"])
        e1 = random.randint(2, 5)
        e2 = random.randint(2, 4)
        return {"regra": "potencia_de_potencia", "base": base, "expoentes": [e1, e2], "visiveis": [e1, e2], "slot": slot}

    if slot == 3:  # 1ª Propriedade com expoente invisível 1
        base = random.choice(["2", "3", "5", "10"])
        e1 = random.randint(2, 9)
        e3 = random.randint(2, 6)
        return {"regra": "multiplicacao", "base": base, "expoentes": [e1, 1, e3], "visiveis": [e1, None, e3], "slot": slot}

    if slot == 4:  # 2ª Propriedade com decimal ou fração
        base = random.choice(["(0,6)", "(0,5)", "(1/2)", "(2/3)"])
        e1 = random.randint(6, 12)
        e2 = random.randint(2, e1 - 2)
        return {"regra": "divisao", "base": base, "expoentes": [e1, e2], "visiveis": [e1, e2], "slot": slot}

    # slot == 5: 3ª Propriedade com bases variadas
    base = random.choice(["11", "13", "(0,4)", "(1/3)"])
    e1 = random.randint(2, 6)
    e2 = random.randint(2, 5)
    return {"regra": "potencia_de_potencia", "base": base, "expoentes": [e1, e2], "visiveis": [e1, e2], "slot": slot}


def gerar_lista_fase(numero_fase):
    gerador = gerar_questao_fase1 if numero_fase == 1 else gerar_questao_fase2
    return [gerador(slot) for slot in range(6)]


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

    if resposta == correta:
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

        if None in visiveis:
            return False, (
                f"💡 Dica (2/3): O {base} sozinho equivale a {base}¹ (expoente 1).\n"
                f"Agora some os três expoentes: {conta_txt} = ?"
            )
        return False, f"💡 Dica (2/3): Faça a soma direta dos expoentes: {conta_txt} = ?"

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
# PONTE API (ESTADO SALVO POR FASE)
# ==========================================

class Api:
    def __init__(self):
        self.fase_atual = 1
        self.estados = {
            1: self._criar_estado_novo(1),
            2: self._criar_estado_novo(2),
        }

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
        }

    def obter_resumo_menu(self):
        """Envia o status de cada fase para exibir nos cartões do Menu."""
        resumo = {}
        for num in (1, 2):
            est = self.estados[num]
            total = len(est["exercicios"])
            if not est["iniciada"]:
                texto = "Pronto para começar"
            elif est["indice"] >= total:
                texto = f"Concluída ({est['acertos_sem_socorro']}/{total} sem dica final)"
            else:
                prefixo = "Revisão" if est["modo_revisao"] else "Em andamento"
                texto = f"{prefixo}: Questão {est['indice'] + 1} de {total}"
            resumo[str(num)] = texto
        return resumo

    def abrir_fase(self, numero_fase):
        """Abre a fase continuando exatamente de onde o aluno parou."""
        self.fase_atual = numero_fase
        est = self.estados[numero_fase]
        est["iniciada"] = True

        # Se o aluno já tinha acertado a questão antes de ir ao menu, avança automaticamente
        if est["acertou_atual"]:
            est["indice"] += 1
            est["erros"] = 0
            est["ultima_resposta"] = None
            est["acertou_atual"] = False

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
        }

        if self.fase_atual == 1:
            base_payload["base"] = formatar_base(item["base"], item["tipo"])
            base_payload["expoente"] = item["expoente"]
        else:
            base_payload["regra"] = item["regra"]
            base_payload["base"] = item["base"]
            base_payload["visiveis"] = item["visiveis"]

        return base_payload

    def verificar_resposta(self, entrada):
        est = self.estados[self.fase_atual]
        texto = entrada.strip()

        # Trava contra Enter duplo / resposta repetida
        if texto and texto == est["ultima_resposta"]:
            return {
                "status": "invalido",
                "mensagem": "⚠️ Você acabou de tentar essa mesma resposta. Digite um valor diferente para não gastar dicas!",
            }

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

            item = est["exercicios"][est["indice"]]
            acertou, mensagem = avaliar_fase1(
                item["base"], item["expoente"], item["tipo"], palpite, est["erros"] + 1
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

            item = est["exercicios"][est["indice"]]
            acertou, mensagem = avaliar_fase2(item, palpite_exp, est["erros"] + 1)

        if acertou:
            if not est["acertou_atual"]:
                est["acertou_atual"] = True
                if est["erros"] < 3:
                    est["acertos_sem_socorro"] += 1
                else:
                    est["para_revisar"].append(item)
            return {"status": "acerto", "mensagem": mensagem}
        else:
            est["ultima_resposta"] = texto
            est["erros"] += 1
            return {"status": "dica", "mensagem": mensagem}

    def trocar_questao_atual(self):
        """Gera uma nova questão aleatória do mesmo tipo no lugar da atual."""
        est = self.estados[self.fase_atual]
        atual = est["exercicios"][est["indice"]]
        slot = atual["slot"]
        gerador = gerar_questao_fase1 if self.fase_atual == 1 else gerar_questao_fase2

        nova = gerador(slot)
        for _ in range(5):
            if nova != atual:
                break
            nova = gerador(slot)

        est["exercicios"][est["indice"]] = nova
        est["erros"] = 0
        est["ultima_resposta"] = None
        est["acertou_atual"] = False
        return self.obter_questao_atual()

    def proxima_questao(self):
        est = self.estados[self.fase_atual]
        est["indice"] += 1
        est["erros"] = 0
        est["ultima_resposta"] = None
        est["acertou_atual"] = False
        return self.obter_questao_atual()

    def iniciar_revisao(self):
        """Cria uma rodada extra só com as questões que usaram a Dica Final."""
        est = self.estados[self.fase_atual]
        est["exercicios"] = list(est["para_revisar"])
        est["para_revisar"] = []
        est["indice"] = 0
        est["erros"] = 0
        est["ultima_resposta"] = None
        est["acertos_sem_socorro"] = 0
        est["modo_revisao"] = True
        est["acertou_atual"] = False
        return self.obter_questao_atual()

    def reiniciar_novos_exercicios(self):
        """Zera a fase atual e sorteia 6 questões inéditas."""
        self.estados[self.fase_atual] = self._criar_estado_novo(self.fase_atual)
        self.estados[self.fase_atual]["iniciada"] = True
        return self.obter_questao_atual()


if __name__ == "__main__":
    api = Api()
    pasta_atual = os.path.dirname(os.path.abspath(__file__))
    caminho_html = os.path.join(pasta_atual, "index.html")

    webview.create_window(
        "Módulo 1: Potências — A Conquista da Matemática",
        url=caminho_html,
        js_api=api,
        width=620,
        height=720,
        min_size=(520, 620),
    )
    webview.start()
