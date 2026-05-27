id = int(input("Digite seu ano de nascimento "))
ano = int(input("Digite o ano atual "))
idade = ano - id
if idade >= 18:
    print(f"Parabéns, você tem {idade} e já é maior de idade.")
else: 
    print (f"Você é menor de idade, tem {idade} anos")
