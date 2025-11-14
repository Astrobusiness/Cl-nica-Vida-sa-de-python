# SISTEMA CLÍNICA VIDA+ – Cadastro de Pacientes

def cadastrar_paciente(pacientes):
    print("\n--- Cadastro de Paciente ---")
    nome = input("Nome do paciente: ").strip()
    if not nome:
        print("Nome inválido. Cadastro cancelado.")
        return

    try:
        idade = int(input("Idade: "))
        if idade <= 0:
            print("Idade deve ser maior que zero.")
            return
    except ValueError:
        print("Idade inválida. Digite apenas números inteiros.")
        return

    telefone = input("Telefone: ").strip()
    if not telefone:
        print("Telefone inválido. Cadastro cancelado.")
        return

    paciente = {
        "nome": nome,
        "idade": idade,
        "telefone": telefone
    }
    pacientes.append(paciente)
    print("Paciente cadastrado com sucesso!")


def ver_estatisticas(pacientes):
    print("\n--- Estatísticas da Clínica ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    total = len(pacientes)
    soma_idades = sum(p["idade"] for p in pacientes)
    idade_media = soma_idades / total

    paciente_mais_novo = min(pacientes, key=lambda p: p["idade"])
    paciente_mais_velho = max(pacientes, key=lambda p: p["idade"])

    print(f"Número total de pacientes: {total}")
    print(f"Idade média dos pacientes: {idade_media:.2f} anos")
    print(f"Paciente mais novo: {paciente_mais_novo['nome']} ({paciente_mais_novo['idade']} anos)")
    print(f"Paciente mais velho: {paciente_mais_velho['nome']} ({paciente_mais_velho['idade']} anos)")


def buscar_paciente(pacientes):
    print("\n--- Busca de Paciente ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    termo = input("Digite o nome (ou parte do nome) do paciente: ").strip().lower()
    resultados = [p for p in pacientes if termo in p["nome"].lower()]

    if not resultados:
        print("Nenhum paciente encontrado.")
        return

    print(f"Foram encontrados {len(resultados)} paciente(s):")
    for p in resultados:
        print(f"- {p['nome']} | {p['idade']} anos | Tel: {p['telefone']}")


def listar_pacientes(pacientes):
    print("\n--- Lista de Pacientes ---")
    if not pacientes:
        print("Nenhum paciente cadastrado.")
        return

    for i, p in enumerate(pacientes, start=1):
        print(f"{i}. {p['nome']} | {p['idade']} anos | Tel: {p['telefone']}")


def exibir_menu():
    print("\n=== SISTEMA CLÍNICA VIDA+ ===")
    print("1. Cadastrar paciente")
    print("2. Ver estatísticas")
    print("3. Buscar paciente")
    print("4. Listar todos os pacientes")
    print("5. Sair")


def main():
    pacientes = []

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cadastrar_paciente(pacientes)
        elif opcao == "2":
            ver_estatisticas(pacientes)
        elif opcao == "3":
            buscar_paciente(pacientes)
        elif opcao == "4":
            listar_pacientes(pacientes)
        elif opcao == "5":
            print("Encerrando o sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()
