from math import cos,tan,sin,radians
angulo=float(input("Digite o angulo que deseja calcular: "))
seno=sin(radians(angulo))
tangente=tan(radians(angulo))
cosseno=cos(radians(angulo))
print("O angulo de {}° possui:\nTangente:{:.2f}\nSeno:{:.2f}\nCosseno:{:.2f}".format(angulo,tangente,seno,cosseno))