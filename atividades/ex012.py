preco=float(input("Insira o preço do produto que deseja descontar:"))
desconto=int(input("Insira o valor do desconto:"))
produto_com_desconto=preco*(1- (desconto/100))
print("O produto que custava {}, com desconto de {}%, agora custa {}".format(preco,desconto,produto_com_desconto))