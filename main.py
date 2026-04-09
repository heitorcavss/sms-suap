#Sistema de Gestão Escolar
#CRUD + Calculo de Média
import os

from func import menu, cadastrar_aluno, show_alunos, update_aluno, remove_aluno, escolha
    
    
def main():
    alunos = []
    while True:
        os.system("cls")
        try:
            menu()
            escolha(alunos)
            input("Pressione Enter para continuar...")
        except ValueError as e:
            print(f"Erro: {e}")
            input("Pressione Enter para tentar novamente...")
        
if __name__ == "__main__":
    main()

    