import listacompras as lc

print("-----Lista de compras-----")
lc.ListaCompras.nome_lista = input("Digite o nome da lista:")
print("---{}---".format(lc.ListaCompras.nome_lista))

opcao = 0
while opcao != 4:
    print("[1]-Adicionar item à lista\n[2]Remover item da lista\n[3]Visualizar Lista\n[4]Concluir e Salvar")
    opcao = int(input("Insira sua opção: "))

    if opcao == 1:
    
