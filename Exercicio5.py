def maior_numero(a, b):
    if a>b:
        print("A é maior, ")
    
    elif a<b:
        print("B é maior")


    else:
        print("A e B, são iguais")

v1 = int(input("Digite um valor (A): "))
v2 = int(input("Digite o segundo valor (B): "))

maior_numero(v1,v2)