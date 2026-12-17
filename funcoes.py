# Arquivo responsável pelas funcionalidades do sistema.
# Contém as funções de cadastro, consulta da quantidade
# e remoção de livros.

from modelos.livro import Livro
from modelos.material_biblioteca import MaterialBiblioteca


def cadastrar_livro():
    while True:
        titulo = input('Digite o título do livro: ').strip()

        if titulo:
            break
        print('O título não pode ficar vazio!')

    while True:
        tema = input('Digite o tema do livro: ').strip()

        if tema:
            break
        print('O tema não pode ficar vazio!')

    while True:
        autor = input('Digite o autor do livro: ').strip()

        if autor:
            break
        print('O autor não pode ficar vazio!')

    while True:
        try:
            ano = int(input('Digite o ano de publicação: '))
            break

        except ValueError:
            print('Digite somente números!')

    Livro(titulo, tema, autor, ano)

    print('Livro cadastrado com sucesso!')


def quantidade_livros():
    total = len(MaterialBiblioteca.catalogo)

    print(f'Total de livros cadastrados: {total}')


def remover_livro():
    if not MaterialBiblioteca.catalogo:
        print('Não existem livros cadastrados!')
        return

    titulo = input('Digite o título do livro que deseja remover: ').strip()

    for livro in MaterialBiblioteca.catalogo:
        if livro.titulo.lower() == titulo.lower():
            MaterialBiblioteca.catalogo.remove(livro)
            print('Livro removido com sucesso!')
            return

    print('Livro não encontrado!')