salario_atual=float(input("Insira o salario do funcionario:$"))
aumento=int(input("Insira a porcentagem do aumento que esse funcionario ira receber:  %"))
salario_com_aumento= salario_atual*(1+aumento/100)
print("Salario com aumento de {}%:{}R$".format(aumento,salario_com_aumento))