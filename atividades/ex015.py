dias_alugados=int(input("Por quantos dias o carro foi alugado:"))
km_percorridos=float(input("Quantos KM foram percorridos com o carro:"))
preco_aluguel=  (60*dias_alugados)+(km_percorridos*0.15)
print("Alugado por {} dias\nKilometros percorridos:{}Km\nO valor do aluguel deve ser:{}R$".format(dias_alugados,km_percorridos,preco_aluguel))