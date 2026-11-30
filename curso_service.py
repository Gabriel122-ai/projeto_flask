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

def listar():
    return lista_disciplina

def cadastrar(nome, cargahoraria, semestre):
    # Sem banco de dados: o novo id é o id do último aluno + 1
    if len(lista_disciplina) == 0:
        novo_id = 1
    else:
        ultimo = lista_disciplina[-1]
        novo_id = ultimo["id"] + 1
    disciplina = {"id": novo_id, "nome": nome, "cargahoraria": cargahoraria, "semestre": semestre}
    lista_disciplina.append(disciplina)
    return disciplina