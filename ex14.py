id = int(input("Digite seu ano de nascimento "))
ano = int(input("Digite o ano atual "))
idade = ano - id
if idade < 18:
    print ("Menor de idade")
elif idade >= 60:
    print ("Idoso")
else:
    print("Maior de idade")
