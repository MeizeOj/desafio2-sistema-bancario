def menu():
    menu = """\n
    =============== MENU ===============
    [1] Depositar
    [2] Sacar
    [3] Extrato
    [4] Nova Conta
    [5] Exibir Contas
    [6] Novo Usuário
    [0] Sair
    => """
    return input(menu)

def depositar(saldo, valor, extrato, /): 
        if valor > 0:
            saldo += valor
            extrato += f"Depósito: R$ {valor:.2f}\n"
            print("\n ===== Depósito realizado com sucesso! =====")

        else:
            print("\nxxxxx Operação falhou! O valor informado é inválido. xxxxx")
        
        return saldo, extrato

def sacar(*, saldo, valor, extrato, limite, numero_saques, limite_saques):
    excedeu_saldo = valor > saldo
    excedeu_limite = valor > limite
    excedeu_saques = numero_saques >= limite_saques

    if excedeu_saldo:
        print("\nxxxxx Operação falhou! Você não tem saldo suficiente. xxxxx")

    elif excedeu_limite:
        print("\nxxxxx Operação falhou! O valor do saque excedeu o limite. xxxxx")

    elif excedeu_saques:
        print("\nxxxxx Operação falhou! Número máximo de saques excedido. Tente novamente amanhã! xxxxx")
       
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print("\n=== Saque realizado com sucesso! ===")
            
    else:
        print("\nxxxxx Operação falhou! O valor informado é inválido. xxxxx")

    return saldo, extrato, numero_saques

def exibir_extrato(saldo, /, *, extrato):
    print("\n=============== Extrato ===============")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("=========================================")

def criar_usuario(usuarios):
    cpf = input("Informe o CPF (somente números): ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\nxxxxx Já existe um usuário com esse CPF! Vá para opção -> Exibir Conta. xxxxx")
        return
    
    nome = input("Infome o nome completo: ")
    data_nascimento = input("Informe a data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (endereço, n - bairro - cidade/UF): ")

    usuarios.append({"nome": nome, "data_nascimento": data_nascimento, "cpf": cpf, "endereco": endereco})

    print("===== Usuário criado com sucesso! =====")

def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None

def criar_conta(agencia, numero_conta, usuarios):
    cpf = input("Informe o CPF do usuário: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n ===== Conta criada com sucesso! =====")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}
    
    print("\nxxxxx Usuário não encontrado, crie um novo usuário. xxxxx")

def listar_contas(contas):
    for conta in contas:    
        linha = f"""\
            Agência:\t{conta['agencia']}
            C/C:\t{conta['numero_conta']}
            Titular:\t{conta['usuario']['nome']}
        """
        print("=" * 100)
        print(linha)

def main():
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    usuarios = []
    contas = []
    numero_conta = 1

    LIMITES_SAQUES = 3
    AGENCIA = "0001"    
       

    while True:
        opcao = menu()

        if opcao == "1":
            valor = float(input("Informe o valor do depósito: "))

            saldo, extrato = depositar(saldo, valor, extrato)
        
        elif opcao == "2":
            valor = float(input("Informe o valor do saque: "))

            saldo, extrato, numero_saques = sacar(
                saldo=saldo,
                valor=valor,
                extrato=extrato,
                limite=limite,
                numero_saques=numero_saques,
                limite_saques=LIMITES_SAQUES,
                )
            
        elif opcao == "3":
            exibir_extrato(saldo, extrato=extrato)

        elif opcao == "6":
            criar_usuario(usuarios)

        elif opcao == "4":
            conta = criar_conta(AGENCIA, numero_conta, usuarios)

            if conta:
                contas.append(conta)
                numero_conta += 1

        elif opcao == "5":
            listar_contas(contas)
        
        elif opcao == "0":
            break

        else:
            print("xxx Operação inválida, por favor selecione a opção desejada. xxx")

main()