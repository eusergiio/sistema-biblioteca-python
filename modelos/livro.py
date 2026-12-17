# Classe Livro, que herda de MaterialBiblioteca.
# Responsável por representar os livros e armazenar
# informações específicas, como autor e ano de publicação.

from modelos.material_biblioteca import MaterialBiblioteca


class Livro(MaterialBiblioteca):

    def __init__(self, titulo, tema, autor, ano):
        super().__init__(titulo, tema)

        self.autor = autor
        self.ano = ano