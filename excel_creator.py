import numpy as np
import pandas as pd

# 1. Definição da função para gerar dados aleatórios
def gerar_dados_aleatorios(tipo_dado, min_val, max_val, tamanho):
    lista_de_valores = []
    
    for i in range(tamanho):
        if tipo_dado == 'int':
            valor = np.random.randint(min_val, max_val)

        elif tipo_dado == 'float':
            valor = float(np.random.randint(min_val, max_val))
            
        lista_de_valores.append(valor)
        
    return lista_de_valores


# 2. Geração das listas com 35 valores únicos
nomes = [
    "Santiago", "Francisco", "João", "Afonso", "Rodrigo", "Martim", "Tomás", 
    "Duarte", "Miguel", "Gabriel", "Lourenço", "Gonçalo", "Dinis", 
    "Guilherme", "Pedro", "Salvador", "Lucas", "Rafael", "Tiago", "Gustavo",
    "JoãoFrancisco", "SantiagoAfonso", "DuarteTomás", "RodrigoMartim", 
    "LourençoGabriel", "MiguelLucas", "PedroVicente", "GuilhermeDinis", 
    "SalvadorGonçalo", "RafaelGustavo", "FranciscoJoão", "SantiagoAfonso", 
    "DuarteLourenço", "GabrielMiguel", "Rodrigo"
]

TAMANHO = len(nomes) # 35

# Chamando a função para criar as listas
recencia = gerar_dados_aleatorios('int', 1, 365, TAMANHO)
frequencia = gerar_dados_aleatorios('int', 1, 500, TAMANHO)
total = gerar_dados_aleatorios('float', 22, 5000, TAMANHO)

# inserir dados por coluna
df = pd.DataFrame([])

df.insert(0,'Clientes', nomes)
df.insert(1, 'Recência (dias)', recencia)
df.insert(2, 'Frequência (compras/ano)', frequencia)
df.insert(3, 'Valor Total No Ano', total)


# Salvar em Excel
df.to_excel("dados_ficticios.xlsx", index=False)
print("Arquivo Excel criado: dados_ficticios.xlsx")
