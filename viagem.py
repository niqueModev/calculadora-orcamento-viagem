print("*-*-"*5)
print("CALCULADORA DE VIAGEM")
print("*-*-"*5)

print("\nAgora conte para a gente: ")
destino = input("Seu destino: ").title()
distancia = float(input("Distância em km: "))
consumo = float(input("Consumo do seu carro (KM/L): "))
preco_combustivel = float(input("Preço do combustivel(Litro): R$"))
pedagio = int(input("Quantidade de pedágios: "))
valor_pedagio = float(input("Valor médio do(s) pedágio(s): "))

#Litros necessários para a viagem
litros = distancia / consumo

#Custo da viagem
custo_viagem = litros * preco_combustivel

#Tempo estimado
velocidade = float(input("Velocidade média de sua viagem: "))
tempo = distancia/velocidade
horas = int(tempo)
minutos = (tempo - horas) * 60

#Total do valor do(s) pedágio(s)
total_pedagio = pedagio * valor_pedagio
print("\n")
print("*-*-"*5)
print("ORÇAMENTO DE VIAGEM")
print("*-*-"*5)

print(f"\nDESTINO: {destino} ")
print(f"DISTÂNCIA: {distancia:.1f} Km")
print(f"CONSUMO MÉDIO: {consumo} Km/L")
print(f"PREÇO DA GASOLINA: R${preco_combustivel:.2f}")
print(f"PREÇO PEDÁGIO(S): R${total_pedagio:.2f}")

print("-"*30)
print(f"\nCombustível necessário: {litros:.2f} litro(s)")
print(f"Tempo estimado: {horas} hora(s) e {minutos:.0f} minutos")
print(f"Custo total da viagem: R${custo_viagem + total_pedagio:.2f}")
print("Tenha uma ótima viagem :)")