import random

print("==Jogo de adivinhação==")
print("Tente adivinhar o número que o dado irá mostrar (1-6)")

entrada = input("Digite [S] para começar o jogo, ou [N] para sair: ")
if entrada == "S" or entrada == "s":
    print("Ótimo! vamos começar!")
elif entrada == "N" or entrada == "n":
    print("Saindo do jogo.")
    exit()



while True:
    dado = random.randint(1,6)
    palpite = int(input("Digite o seu palpite:"))
    if palpite == dado:
        print("Parabéns! Você acertou o número do dado!")
        break
    elif palpite is str:
        print("Por favor, digite um número válido.")
    elif palpite is float:
        print("Por favor, digite um número inteiro.")
    else:
        print("Tente novamente! O número do dado era:", dado)
