import random

print("Jogo: Adivinhe o Numero!")

numero_secreto = random.randint(1,10)

jogador = int(input("Escolha entre um numero de 1 a 10:").capitalize())
print(f"Computador escolheu: {numero_secreto}")

if jogador == numero_secreto:
    print("Você venceu!")
    
else:
    print("Você perdeu!")