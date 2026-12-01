alunos = {}
def cadastrar(nome,nota):
    alunos[nome] = nota

def buscar(nome):
    return alunos.get(nome)

def media_geral():
    if len(alunos) == 0:
        return None
    return sum(alunos.values()) / len(alunos)

cadastrar("ana", 8.5)
cadastrar("bruno", 6.0)
cadastrar("carla", 9.2)

print(f"nota da ana: {buscar('ana')}")
print(f"nota do diego: {buscar('diego')}")
print(f"mesia geral: {media_geral():.2f}")