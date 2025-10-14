print("Bienvenidos a la calculadora de millas a kilometros")
print("Escribe el numero de millas")
millas = input() #String
print("El tipo de dat de la variable millas es:", type(millas))
#Covertir de string a numero
millas = float(millas)
print("El tipo de dat de la variable millas es:", type(millas))10

# 1 milla = 1.609 kms
kilometros = millas * 1.609

print("Millas ingresadas:", millas)
print("En Kilometros son:", kilometros)
