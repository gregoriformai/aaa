import random

print("Jogo Jokenpo!")

opcoes = ["Pedra", "Papel" , "Tesoura"]
pc= random.choice(opcoes)

jogador = str(input("Escolha entre Pedra, Papel ou Tesoura:").capitalize())

print(f"Computador escolheu: {pc}")


if jogador == pc:
    print("Empate!")
    
elif (jogador == "Pedra" and pc == "Tesoura") or \
     (jogador == "Papel" and pc == "Pedra") or \
     (jogador == "Tesoura" and pc == "Papel"):
     print("Você venceu!")
    
else:
    print("Você perdeu!")