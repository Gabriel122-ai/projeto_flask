lista_curso = [
    {"id": 1, "nome": "Tecnico em Informatica",
     "area": "Informacao e Comunicaçao"},
    {"id": 2, "nome": "Tecnico em Administração",
     "area": "Gestão e negócios"},
    {"id": 3, "nome": "Tecnico em Eletrotecnica",
     "area": "Controle e Processos Industriais"},
]

def listar():
    return lista_curso

def cadastrar(nome, area):
    novo_id = len(lista_curso) + 1

    curso = {
        "id": novo_id,
        "nome": nome,
        "area": area
    }

    lista_curso.append(curso)