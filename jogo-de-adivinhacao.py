import random

def adivinhacao():
    numero = random.randint(1, 100)
    tentativas = 0

    print('Bem vindo ao jogo!')
    print('Tente descobrir qual é o número de 1 a 100')

    while True:
        try:
            palpite = int(input('Digite qual é o seu palpite: '))
            tentativas += 1

            if palpite == numero:
                print('-' * 30)
                print(f'Parabéns você acertou em {tentativas} tentativas!')
                print('-' * 30)
                break
            elif palpite < numero:
                print('Tente novamente, o número é maior')
            else:
                print('Tente novamente, o número é menor')
        except ValueError:
            print('Entrada inválida. Digite um número inteiro.')

adivinhacao()
