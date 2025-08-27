tabuleiro = [
    [' ', ' ', ' '],
    [' ', ' ', ' '],
    [' ', ' ', ' '],
]

jogador = 'x'

def exibeTabuleiro():
    for linha in tabuleiro:
        print('|'.join(linha))
        print ('-' * 5)

def jogada(linha, coluna):
    if (
        linha < 0 or 
        linha > 2 or 
        coluna < 0 or 
        coluna > 2 or 
        tabuleiro[linha][coluna] != ' '
    ):
        print('Jogada inválida!')
        return jogador
    tabuleiro[linha][coluna] = jogador
    return 'o' if jogador == 'x' else 'x'

def temganhador():

    """ Verifica Linhas """

    for linha in range(3):
        if (
            tabuleiro[linha][0] != ' ' and
            tabuleiro[linha][0] == tabuleiro[linha][1] and
            tabuleiro[linha][0] == tabuleiro[linha][2]
        ):
            print(f'{tabuleiro[linha][0]} GANHOU!!')
            return True

    """ Verifica Colunas """

    for coluna in range(3):
        if (
            tabuleiro[0][coluna] != ' ' and
            tabuleiro[0][coluna] == tabuleiro[1][coluna] and
            tabuleiro[0][coluna] == tabuleiro[2][coluna]
        ):
            print(f'{tabuleiro[0][coluna]} GANHOU!!')
            return True

    """ Verificar diagonais"""
    if (
        tabuleiro [1][1] != ' ' and
        (
            (
                tabuleiro[0][0] == tabuleiro[1][1] and
                tabuleiro[0][0] == tabuleiro [2][2]
            ) or
            (
                tabuleiro[0][2] == tabuleiro[1][1] and
                tabuleiro[1][1] == tabuleiro [2][0]
            )
        )
    ):
        print(f'{tabuleiro[1][1]} GANHOU!!')
        return True

    """ Se nao teve nenhum ganhador"""
    return False

def temempate():
    for linha in range(3):
        for coluna in range(3):
            if tabuleiro[linha][coluna] == ' ':
                return False
    print ('Acabou empatado!')
    return True

while True:
    print(f'Jogador da vez: {jogador}')
    try:
        linha = int(input('digite a linha: '))
        coluna = int(input('digite a coluna: '))
        jogador = jogada(linha, coluna)
    except (ValueError, IndexError):
        print('Digite valores numericos entre 0 e 2')
    exibeTabuleiro()
    if temganhador() or temempate():
        break