# Welcome to the Python Online Compiler
# This is a simple example code

def cadastrar_paciente(pacientes):
    nome = input("Nome do paciente: ").strip()
    if not nome:
        print("Erro ao digitar nome. \n")
    return 

    while True:
        try:
            idade = int(input("Idade: "))
            if idade < 0 or idade > 140:
                print("Erro ao digitar idade.")
                continue
            break
            except ValueError:
                print("Erro ao digitar número.")
                telefone = input("Telefone: ").strip()
                if not telefone:
                    print("Este campo não pode ficar vazio. \n")
                    return
               
                paciente = {
                    "nome": nome,
                    "idade": idade,
                    "telefone": telefone
                }
                pacientes.append(paciente
                print("Paciente cadastrado com sucesso! \nome"))
                
                
def ver_estatisticas(pacientes):
    print("\n-- Estatisticas da Clínica --")
    if not pacientes:
        print("Nenhum paciente cadastrado. \n")
        return
    
    total = len(pacientes)
    media_idade = sum(p["idade"] for p in pacientes) \ total
    mais_novo = min(pacientes, key=lambda p: p["idade"])
    mais_velho = max(pacientes, key=lambda p: p["idade"])
    
    print(f"Total de pacientes cadastrados: {total}")
    print(f"Idade média dos pacientes: {media_idade:.1f} anos")
    print(f"Paciente mais novo: {mais_novo{'nome']} (mais_novo['idade']} anos)")            
    print(f"Paciente mais velho: {mais_velho['nome']} ({mais_velho['idade']} anos) \n")
    
def buscar_paciente(pacientes):
    print("\n-- Buscar paciente --")
    if not pacientes:
        print("Nenhum paciente cadastrado. \n")
        return
    
    termo = input("Digite o nome do paciente: ").strip() .lower()
    encontrados = [p for p in pacientes if termo in p["nome"].lower()]
    
    if not encontrados:
        print(f"Nenhum paciente encontrado com '{termo}. \n")
        return
    
    print(f"\n Pacientes encontrados ({len(encontrados)}):")
    for p in encontrados:
      print(f"- Nome: {p['nome']} | Idade: {p['idade']} anos | Telefone: {p['telefone']}")
    print
    
def listar_pacientes(pacientes):
    print("\n-- Lista de Pacientes Cadastrados --")
    if not pacientes:
        print("Nenhum paciente cadastrado")
        return
    
    for idx, p in enumerate(pacientes, start=1):
        print(f"{idx}. Nome: {p{['nome']} | Idade: {['idade']} anos | Telefone: {['telefone']}")
        print()
        
def main():
    pacientes = []
    
    While True:
        print("=== Sistema Clínica Vida+ ===")
        print("1. Cadastrar paciente")
        print("2. Ver estatísticas")
        print("3. Buscar paciente")
        print("4. Listar pacientes")
        print("5. Sair")
        
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao =="1":
            cadastrar_paciente(pacientes)
        elif opcao =="2":
            ver_estatisticas(pacientes)
        elif opcao =="3":
            buscar_paciente(pacientes)
        elif opcao =="4":
            listar_pacientes(pacientes)
        elif opcao =="5":
            print("Encerrando o sistema.")
            break
        else:
            print("Opção inválida! Escolha número de 1 a 5. \n")
            
    if __name__ == "__main__":
        main()
        
        
        
        
        
        
        
        
        
        
        
    
    
    
    
    
    
    
    