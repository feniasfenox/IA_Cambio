import random
import csv
import os
import time

# ============================================
#  SISTEMA DE PREVISÃO CAMBIAL INTELIGENTE
# ============================================

# Dados históricos oficiais (fecho de dezembro)
taxas_historicas = {
    "USD": [74.90, 63.83, 63.87, 63.90, 63.91],
    "EUR": [92.02, 72.32, 68.18, 70.65, 66.79],
    "ZAR": [5.11, 4.02, 3.77, 3.47, 3.41],
    "GBP": [101.83, 86.23, 76.83, 81.24, 80.48],
    "BRL": [14.44, 11.46, 11.20, 10.34, 10.34],
    "CNY": [11.49, 10.05, 9.40, 8.74, 8.74]
}

# Caminho do arquivo CSV onde as previsões serão salvas
ARQUIVO_PREVISOES = "previsoes_cambiais.csv"

# Função: Carregar previsões anteriores do arquivo (memória)
# ------------------------------------------------------------
def carregar_previsoes_passadas():
    previsoes_passadas = {}
    if os.path.exists(ARQUIVO_PREVISOES):
        with open(ARQUIVO_PREVISOES, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for linha in reader:
                moeda = linha["Moeda"]
                taxa = float(linha["Taxa Prevista"])
                if moeda not in previsoes_passadas:
                    previsoes_passadas[moeda] = []
                previsoes_passadas[moeda].append(taxa)
    return previsoes_passadas

# Função: Gerar previsão para uma moeda
# ------------------------------------------------------------
def prever_taxa(taxas_passadas):
    """Simula previsão cambial com tendência e incerteza humana"""
    variacoes = []
    for i in range(1, len(taxas_passadas)):
        variacao = (taxas_passadas[i] - taxas_passadas[i - 1]) / taxas_passadas[i - 1]
        variacoes.append(variacao)

    # Tendência média histórica
    media_variacao = sum(variacoes) / len(variacoes)

    # Incerteza aleatória (±2%)
    fator_aleatorio = random.uniform(-0.02, 0.02)

    # Previsão ajustada
    previsao = taxas_passadas[-1] * (1 + media_variacao + fator_aleatorio)

    # Gera taxas de compra e venda
    compra = previsao - random.uniform(0.1, 0.4)
    venda = previsao + random.uniform(0.1, 0.4)

    return round(previsao, 2), round(compra, 2), round(venda, 2)

# ------------------------------------------------------------
# Função: Salvar novas previsões no arquivo CSV
# ------------------------------------------------------------
def salvar_previsoes(ano, dados):
    cabecalho = ["Ano", "Moeda", "Taxa Prevista", "Compra", "Venda"]
    existe = os.path.exists(ARQUIVO_PREVISOES)

    with open(ARQUIVO_PREVISOES, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not existe:
            writer.writerow(cabecalho)
        for moeda, valores in dados.items():
            writer.writerow([ano, moeda, valores[0], valores[1], valores[2]])

# ------------------------------------------------------------
# EXECUÇÃO PRINCIPAL
# ------------------------------------------------------------
if __name__ == "__main__":
    print("=== PREVISÕES CAMBIAIS INTELIGENTES ===\n")
    time.sleep(0.5)

    # Carrega previsões anteriores (se houver)
    memoria_previsoes = carregar_previsoes_passadas()
    if memoria_previsoes:
        print(" Memória ativada — ajustando previsões com base em anos anteriores...\n")
    else:
        print(" Nenhuma previsão anterior encontrada. Iniciando aprendizado...\n")
    time.sleep(1)

    ano_inicial = 2025
    ano_final = 2030

    for ano in range(ano_inicial, ano_final + 1):
        print(f"\n=== PREVISÕES PARA O ANO {ano} ===\n")
        previsoes_ano = {}

        for moeda, taxas in taxas_historicas.items():
            # Se a moeda já tem previsões passadas, adiciona-as à base de cálculo
            if moeda in memoria_previsoes:
                taxas_completas = taxas + memoria_previsoes[moeda]
            else:
                taxas_completas = taxas

            previsao, compra, venda = prever_taxa(taxas_completas)
            previsoes_ano[moeda] = (previsao, compra, venda)

            print(f"--- {moeda} ---")
            print(f"Taxa prevista: {previsao} MZN")
            print(f"Taxa de COMPRA: {compra} MZN")
            print(f"Taxa de VENDA:  {venda} MZN")
            print("**************************************")
            time.sleep(0.4)

        # Salva previsões do ano atual (aprendizado contínuo)
        salvar_previsoes(ano, previsoes_ano)

    print("\n Previsões concluídas com sucesso!")
    print("\n(Os valores mudam a cada execução, simulando aprendizado e incerteza real.)")
