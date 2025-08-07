import os
os.system("cls")
#dicionario
#colecao desordenada de um par de dados;

#para utilizar um dicionario, é necessario adicionar a sinxtaxe:
"""
<nome do dicionario> = {
    <key1> : <value1>,
    <key2> : <value2>,
    <key3> : <value3>,
    <keyN> : <valueN>,
}
"""
#criacao de um dicionario vazio
#l = [] # ou list()
#t = () # ou tuple()
#d = {}
#d = dict()

aluno = {
    "nome": "Carlos",
    "idade": 21,
    "curso": "TDS",
}

print(aluno)

#acessando os valores
print(aluno["nome"])
print(aluno.get("cel"))
print(aluno.get("curso"))

#alterar um value (valor)
print(aluno)
aluno["idade"] = 90
print(aluno)
#aluno["idade"] = int(input("Idade:"))
#print(aluno)

#adiconar nova key (chave)
aluno["nota"] = 9.5
print(aluno)

#remover valores
aluno.pop("curso")
print(aluno)

#principais metodos
print(aluno.get("curso"))
print(aluno.keys())
print(aluno.values())
print(aluno.items())
print(aluno.update({"nome":"ana"}))
print(aluno)
#print(aluno.pop("curso"))
print(aluno)

os.system("cls")
print(aluno)
aluno.clear()
print(aluno)
#aluno.pop("nome")
#del aluno["nome"]

#aluno.clear()
#del aluno

os.system("cls")

aluno = {
    "nome": "Carlos",
    "idade": 21,
    "curso": "TDS",
}

print(aluno)

#exibindo os campos
for n, k in enumerate(aluno.keys()):
    print(f"Campo {n}: {k}")

print()
#exibindo os values
for n, v in enumerate(aluno.values()):
    print(f"Valor {n}: {v}")

print()
#exibindo os items
for k, v in aluno.items():
    print(f"{k}: {v}")

print()
#aluno.pop("nome")
for k, v in aluno.items():
    print(f"{k}: {v}")

#informacao bonus!@!@!!@!!!!
os.system("cls")
turma = {
    "aluno1": {"nome": "Joao", "nota": 7.5},
    "aluno2": {"nome": "Maria", "nota": 8},
}

print(turma)
print(turma["aluno2"]["nota"])

x = "BANANA"
x.replace()

"""
EXERCICIO - 
crie um dicionario com (quaisquer) 5 campos e crie o seguinte menu:

0 - sair
0.5 criar dicionario
1 - exibir o dicionario
2 - alterar valor(value)
3 - acrescentar chave(key)
4 - remover um item
5 - remover todos os items

"""