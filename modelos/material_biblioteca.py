 # Classe principal do sistema de biblioteca.
# Responsável por armazenar os materiais cadastrados,
# definir seus atributos e listar o catálogo.

class MaterialBiblioteca:
    catalogo = []

    def __init__(self, titulo, tema):
        self.titulo = titulo
        self.tema = tema
        MaterialBiblioteca.catalogo.append(self)

    def __str__(self):
        return f'{self.titulo} | {self.tema}'


    @classmethod
    def listar_materiais(cls):
        for material in cls.catalogo:
            print(material)

        print(f"Total de materiais cadastrados: {len(cls.catalogo)}")