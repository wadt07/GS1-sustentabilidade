# GS - Solucoes em Energias Renovaveis e Sustentaveis
# Guilherme Wadt de Oliveira - RM 569375
# Gustavo Naville Tobara - RM 570674
# Pedro Henrique Silva Santos - RM 571537

import random
import time

# =============================================
# DADOS SIMULADOS DA MISSAO
# =============================================

def gerar_dados_missao():
    dados = {
        "temperatura": round(random.uniform(20, 120), 1),   # graus C
        "energia_bateria": round(random.uniform(5, 100), 1), # %
        "energia_solar": round(random.uniform(0, 100), 1),   # % de captacao
        "comunicacao": random.choice(["Estavel", "Instavel", "Falha"]),
        "modulo_propulsao": random.choice(["Operacional", "Falha"]),
        "modulo_suporte_vida": random.choice(["Operacional", "Falha"]),
        "modulo_energia": random.choice(["Operacional", "Falha"]),
        "velocidade_km_s": round(random.uniform(5.0, 8.5), 2),
        "altitude_km": round(random.uniform(350, 450), 1),
        "consumo_watts": round(random.uniform(200, 800), 1),
        "potencia_solar_watts": round(random.uniform(100, 600), 1),
    }
    return dados


# =============================================
# CALCULO DE ENERGIA E POTENCIA
# =============================================

def calcular_energia(dados):
    # energia = potencia x tempo (aqui simulamos 1 hora de operacao)
    tempo_horas = 1
    energia_gerada_wh = dados["potencia_solar_watts"] * tempo_horas
    energia_consumida_wh = dados["consumo_watts"] * tempo_horas
    balanco = energia_gerada_wh - energia_consumida_wh

    return {
        "energia_gerada_wh": round(energia_gerada_wh, 2),
        "energia_consumida_wh": round(energia_consumida_wh, 2),
        "balanco_energetico_wh": round(balanco, 2),
        "sustentavel": balanco >= 0
    }


# =============================================
# GERACAO DE ALERTAS
# =============================================

def gerar_alertas(dados, energia):
    alertas = []

    # alertas de temperatura
    if dados["temperatura"] > 80:
        alertas.append(("CRITICO", "TEMPERATURA", f"Superaquecimento detectado: {dados['temperatura']}C (limite: 80C)"))
    elif dados["temperatura"] > 65:
        alertas.append(("ATENCAO", "TEMPERATURA", f"Temperatura elevada: {dados['temperatura']}C"))

    # alertas de energia
    if dados["energia_bateria"] < 20:
        alertas.append(("CRITICO", "BATERIA", f"Bateria critica: {dados['energia_bateria']}% (minimo: 20%)"))
    elif dados["energia_bateria"] < 40:
        alertas.append(("ATENCAO", "BATERIA", f"Bateria baixa: {dados['energia_bateria']}%"))

    # alerta de energia solar
    if dados["energia_solar"] < 30:
        alertas.append(("ATENCAO", "SOLAR", f"Captacao solar baixa: {dados['energia_solar']}%"))

    # alerta de balanco energetico
    if not energia["sustentavel"]:
        alertas.append(("ATENCAO", "ENERGIA", f"Balanco negativo: consumindo {abs(energia['balanco_energetico_wh'])}Wh a mais do que gera"))

    # alertas de comunicacao
    if dados["comunicacao"] == "Falha":
        alertas.append(("CRITICO", "COMUNICACAO", "Perda total de comunicacao com a missao"))
    elif dados["comunicacao"] == "Instavel":
        alertas.append(("ATENCAO", "COMUNICACAO", "Sinal de comunicacao instavel"))

    # alertas de modulos
    if dados["modulo_propulsao"] == "Falha":
        alertas.append(("CRITICO", "PROPULSAO", "Modulo de propulsao com falha"))
    if dados["modulo_suporte_vida"] == "Falha":
        alertas.append(("CRITICO", "SUPORTE VIDA", "Modulo de suporte a vida com falha - EMERGENCIA"))
    if dados["modulo_energia"] == "Falha":
        alertas.append(("CRITICO", "MOD. ENERGIA", "Modulo de energia com falha"))

    # alerta de velocidade
    if dados["velocidade_km_s"] < 7.0:
        alertas.append(("CRITICO", "VELOCIDADE", f"Velocidade orbital critica: {dados['velocidade_km_s']} km/s"))

    return alertas


# =============================================
# TOMADA DE DECISAO AUTOMATICA
# =============================================

def tomar_decisao(dados, alertas, energia):
    criticos = [a for a in alertas if a[0] == "CRITICO"]
    atencoes = [a for a in alertas if a[0] == "ATENCAO"]

    decisoes = []

    # decisoes baseadas nos alertas criticos
    if any("TEMPERATURA" in a[1] for a in criticos):
        decisoes.append(">> Acionar sistema de resfriamento de emergencia")
        decisoes.append(">> Reduzir carga dos modulos nao essenciais")

    if any("BATERIA" in a[1] for a in criticos):
        decisoes.append(">> Ativar modo de economia de energia")
        decisoes.append(">> Redirecionar energia solar direto para bateria")

    if any("COMUNICACAO" in a[1] for a in criticos):
        decisoes.append(">> Tentar reestabelecer comunicacao pelo canal secundario")
        decisoes.append(">> Ativar beacon de emergencia")

    if any("SUPORTE VIDA" in a[1] for a in criticos):
        decisoes.append(">> EMERGENCIA: Protocolo de sobrevivencia ativado")
        decisoes.append(">> Iniciar procedimento de retorno imediato")

    if any("PROPULSAO" in a[1] for a in criticos):
        decisoes.append(">> Acionar propulsores de reserva")

    if any("VELOCIDADE" in a[1] for a in criticos):
        decisoes.append(">> Acionar correcao orbital de emergencia")

    if not energia["sustentavel"]:
        decisoes.append(">> Reposicionar paineis solares para maximizar captacao")
        decisoes.append(">> Desligar sistemas secundarios para equilibrar consumo")

    # nivel de risco geral
    if len(criticos) >= 3:
        nivel = "ALTO"
        decisoes.append(">> MISSAO EM RISCO: Considerar abort e retorno de emergencia")
    elif len(criticos) >= 1:
        nivel = "MEDIO"
    elif len(atencoes) >= 2:
        nivel = "MEDIO"
    elif len(atencoes) >= 1:
        nivel = "BAIXO"
    else:
        nivel = "NORMAL"
        decisoes.append(">> Manter operacao padrao. Sem acoes necessarias.")

    return nivel, decisoes


# =============================================
# VISUALIZACAO DOS DADOS (terminal)
# =============================================

def exibir_painel(dados, alertas, energia, nivel, decisoes):
    print("\n" + "=" * 55)
    print("   SISTEMA DE MONITORAMENTO - MISSAO ESPACIAL")
    print("   Energias Renovaveis e Sustentabilidade")
    print("=" * 55)

    # dados operacionais
    print("\n[TELEMETRIA OPERACIONAL]")
    print(f"  Temperatura          : {dados['temperatura']} C")
    print(f"  Velocidade orbital   : {dados['velocidade_km_s']} km/s")
    print(f"  Altitude             : {dados['altitude_km']} km")
    print(f"  Comunicacao          : {dados['comunicacao']}")

    # dados de energia
    print("\n[SISTEMAS DE ENERGIA]")
    print(f"  Bateria              : {dados['energia_bateria']} %")
    print(f"  Captacao Solar       : {dados['energia_solar']} %")
    print(f"  Potencia Solar       : {dados['potencia_solar_watts']} W")
    print(f"  Consumo atual        : {dados['consumo_watts']} W")
    print(f"  Energia gerada/h     : {energia['energia_gerada_wh']} Wh")
    print(f"  Energia consumida/h  : {energia['energia_consumida_wh']} Wh")
    balanco = energia['balanco_energetico_wh']
    sinal = "+" if balanco >= 0 else ""
    sustentavel = "SUSTENTAVEL" if energia['sustentavel'] else "DEFICIT ENERGETICO"
    print(f"  Balanco energetico   : {sinal}{balanco} Wh  [{sustentavel}]")

    # status dos modulos
    print("\n[STATUS DOS MODULOS]")
    modulos = {
        "Propulsao": dados["modulo_propulsao"],
        "Suporte de vida": dados["modulo_suporte_vida"],
        "Energia": dados["modulo_energia"],
    }
    for nome, status in modulos.items():
        marcador = "OK" if status == "Operacional" else "!!"
        print(f"  [{marcador}] {nome:<18} : {status}")

    # alertas
    print("\n[ALERTAS ATIVOS]")
    if not alertas:
        print("  Nenhum alerta. Missao dentro do normal.")
    else:
        for tipo, sistema, mensagem in alertas:
            print(f"  [{tipo}] {sistema}: {mensagem}")

    # nivel de risco e decisoes
    print(f"\n[NIVEL DE RISCO GERAL: {nivel}]")
    print("\n[ACOES AUTOMATICAS RECOMENDADAS]")
    for d in decisoes:
        print(f"  {d}")

    print("\n" + "=" * 55)


# =============================================
# LOOP DE MONITORAMENTO CONTINUO
# =============================================

def monitoramento_continuo(ciclos=3, intervalo=2):
    print("\nIniciando monitoramento da missao espacial...")
    print("Grupo: Guilherme Wadt | Gustavo Naville | Pedro Henrique")
    print("RMs: 569375 | 570674 | 571537")

    for i in range(1, ciclos + 1):
        print(f"\n--- CICLO DE LEITURA #{i} ---")
        time.sleep(intervalo)

        dados = gerar_dados_missao()
        energia = calcular_energia(dados)
        alertas = gerar_alertas(dados, energia)
        nivel, decisoes = tomar_decisao(dados, alertas, energia)
        exibir_painel(dados, alertas, energia, nivel, decisoes)

    print("\nMonitoramento encerrado.")


# =============================================
# RODA O PROGRAMA
# =============================================

if __name__ == "__main__":
    monitoramento_continuo(ciclos=3, intervalo=1)
