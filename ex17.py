temperatura = float(input("Informe a temperatura atual em °C: "))
if temperatura < 18:
    print("Frio") 
elif 18 >= temperatura <= 30:
    print("Agradável")
else:
    print("Calor")
print("alterado por outra pessoa")
