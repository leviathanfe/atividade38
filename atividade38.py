# Classificação de Temperatura de CPU com Risco
# Receba a temperatura da CPU e mostre o status:

# Até 50°C → “Normal”

# De 51°C a 70°C → “Atenção”

# Acima de 70°C → “Crítico”
# E se o valor for negativo ou acima de 150°C, exiba “Erro: leitura inválida.”

temperatura = float(input("Insira A Temperatura: "))

if temperatura > 150 or temperatura < 0:
    print("Erro: leitura inválida! ")
if temperatura >= 0 and temperatura <= 50:
    print("Temperatura Normal...")
if temperatura >=51 and temperatura <=70:
    print("Temperatura elevada, atenção!")
if temperatura > 70 and temperatura <= 150:
    print("Temperatura em nível crítico, risco de superaquecimento!")
