def menu():
    print("\nSUAP - Sistema Unificado de Administração Pública\n")
    print('''
1 - Cadastrar Aluno   2- Listar Alunos
3 - Editar Aluno      4 - Excluir Aluno
5 - Sair\n''')
    
def cadastrar_aluno(alunos):
    try:
        nome = input("Digite o nome do aluno: ")
        curso = input("Digite o curso do aluno: ")
        n1 = float(input("Digite a nota 1: "))
        n2 = float(input("Digite a nota 2: "))
        matricula = '2026' + str(len(alunos) + 1).zfill(4)
    
    
        aluno = {
            'matricula': matricula,
            'nome': nome,
            'curso': curso,
            'n1': n1,
            'n2': n2
        }
        alunos.append(aluno)
        print(f"Aluno {nome} cadastrado com matrícula {matricula}.")
    except ValueError:
        print("Entrada inválida. Certifique-se de digitar as notas corretamente.")

def remove_aluno(alunos):
    matricula = input("Digite a matrícula do aluno para remover: ")
    
    for aluno in alunos:
        if aluno['matricula'] == matricula:
            alunos.remove(aluno)
            print(f"Aluno {aluno['nome']} removido com sucesso.")
            return
        else:
            raise ValueError("Matrícula não encontrada. Tente novamente.")

def update_aluno(alunos):
    matricula = input("Digite a matrícula do aluno para editar: ")
    
    for aluno in alunos:
        if aluno['matricula'] == matricula:
            print("Qual campo deseja editar? (1 - Nome, 2 - Curso, 3 - Nota 1, 4 - Nota 2)")
            campo = int(input("Digite a opção desejada: "))
            if campo == 1:
                nome_novo = input("Digite o novo nome: ")
                aluno['nome'] = nome_novo
            elif campo == 2:
                curso_novo = input("Digite o novo curso: ")
                aluno['curso'] = curso_novo
            elif campo == 3:
                n1_novo = float(input("Digite a nova nota 1: "))
                aluno['n1'] = n1_novo
            elif campo == 4:
                n2_novo = float(input("Digite a nova nota 2: "))
                aluno['n2'] = n2_novo
            else:
                raise ValueError("Opção inválida. Tente novamente.")
            print(f"Aluno {aluno['nome']} atualizado com sucesso.")
    
def show_alunos(alunos):
    if not alunos:
        raise ValueError("Nenhum aluno cadastrado. Cadastre um aluno para listar.")
        
    #Imprimir: tudo, por curso, por nome, por aprovação
    
    filtrar = int(input("Deseja filtrar os alunos por: 1- Curso, 2- Nome, 3- Aprovados, 4- Reprovados, 5- Todos: "))
    
    if filtrar in [1, 2, 5]:
        print(f"\n{'Matrícula':<15} | {'Nome':<22} | {'Curso':<24} | {'N1':<8} | {'N2':<8}")
        print("-" * 85)
    else:
        print(f"\n{'Matrícula':<15} | {'Nome':<22} | {'Curso':<24} | {'N1':<8} | {'N2':<8} | {'Média':<8}")
        print("-" * 95)
        
    match filtrar:
        case 1:
            busca = input("Digite o curso: ").lower()
            for a in alunos:
                if a['curso'].lower() == busca:
                    print(f"{a['matricula']:<15} | {a['nome']:<22} | {a['curso']:<24} | {a['n1']:<8} | {a['n2']:<8}")
        case 2:
            busca = input("Digite o nome: ").lower()
            for a in alunos:
                if a['nome'].lower() == busca:
                    print(f"{a['matricula']:<15} | {a['nome']:<22} | {a['curso']:<24} | {a['n1']:<8} | {a['n2']:<8}")
        case 3:
            for a in alunos:
                media = (a['n1'] + a['n2']) / 2
                if media >= 6:
                    print(f"{a['matricula']:<15} | {a['nome']:<22} | {a['curso']:<24} | {a['n1']:<8} | {a['n2']:<8} | {media:<8.1f}")
        case 4:
            for a in alunos:
                media = (a['n1'] + a['n2']) / 2
                if media < 6:
                    print(f"{a['matricula']:<15} | {a['nome']:<22} | {a['curso']:<24} | {a['n1']:<8} | {a['n2']:<8} | {media:<8.1f}")
        case 5:
            for a in alunos:
                print(f"{a['matricula']:<15} | {a['nome']:<22} | {a['curso']:<24} | {a['n1']:<8} | {a['n2']:<8}")
        case _:
            raise ValueError("Opção inválida. Tente novamente.")
   
          
def escolha(alunos):
    
    escolha = int(input("Digite a opção desejada: "))
    
    if escolha == 1:
        cadastrar_aluno(alunos)
    elif escolha == 2:
        show_alunos(alunos)
    elif escolha == 3:
        update_aluno(alunos)
    elif escolha == 4:
        remove_aluno(alunos)
    elif escolha == 5:
        print("Saindo do sistema...")
        exit()
    else: 
        raise ValueError("Opção inválida. Tente novamente.")