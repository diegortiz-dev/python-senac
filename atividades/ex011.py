largura = float(input("Insira a largura da parede:"))
altura = float(input("Insira a altura da parede:"))
area_da_parede=largura*altura
tinta_necessaria=area_da_parede/2
print("Sua parede tem dimensão de {}x{} e sua area é de {}m²\nPara pintar essa parede voce precisa de {}l de tinta".format(largura,altura,area_da_parede,tinta_necessaria))
