# Arquivo principal do sistema.
# Responsável por exibir o menu e controlar
# a navegação entre as funcionalidades da biblioteca.

from modelos.material_biblioteca import MaterialBiblioteca
from funcoes import cadastrar_livro, quantidade_livros, remover_livro


def menu():
    print("""
    +--------------------------------+
    |          BIBLIOTECA            |
    +--------------------------------+
    |                                |
    |  1 - Cadastrar livro           |
    |  2 - Listar livros             |
    |  3 - Quantidade de livros      |
    |  4 - Remover livro             |
    |  0 - Sair                      |
    |                                |
    +--------------------------------+
    """)

    escolha = input('Escolha uma opção: ') 

    if escolha == '1':
        cadastrar_livro()

    elif escolha == '2':
        MaterialBiblioteca.listar_materiais()

    elif escolha == '3':
        quantidade_livros()

    elif escolha == '4':
        remover_livro()

    elif escolha == '0':
        print('Encerrando o programa...')
        return

    else:
        print('Opção inválida!')

    menu()


menu()