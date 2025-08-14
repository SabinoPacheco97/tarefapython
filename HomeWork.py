# Crie uma lista vazia chamada my_list
my_list = []
print("Lista criada:", my_list)
# Adicione os seguintes elementos à minha_lista: 10, 20, 30, 40
my_list.extend([10, 20, 30, 40])
print("Lista após adicionar elementos:", my_list)
# Insira o valor 15 na segunda posição da lista (índice 1)
my_list.insert(1, 15)
print("Lista após inserir 15 na segunda posição:", my_list)
# Estenda my_list com outra lista: [50, 60, 70]
my_list.extend([50, 60, 70])
print("Lista após estender com [50, 60, 70]:", my_list)
# Remova o último elemento de my_list
my_list.pop()
print("Lista após remover o último elemento:", my_list)
# Classifique my_list em ordem crescente
my_list.sort()
print("Lista após classificar em ordem crescente:", my_list)
# Encontre e imprima o índice do valor 30 em my_list
index_30 = my_list.index(30)
print("O índice do valor 30 é:", index_30)
