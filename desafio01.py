def menu():
  menu = """

    [d]    Depositar
    [s]    Sacar
    [e]    Extrato
    [cu]   Cadastrar usuário
    [cc]   Cadastrar conta
    [lc]   Listar contas
    [q]    Sair

  => """
  return input(menu)


def depositar(valor, saldo, extrato, /):
  if valor > 0:
    saldo += valor
    extrato += f"Depósito: R$ {valor:.2f}\n"
    print("\n*** Depósito realizado com sucesso! ***")
  else:
    print("\n--> Operação falhou! O valor informado é imválido. <--")
  return saldo, extrato


def sacar(*, valor, saldo, extrato, limite, numero_saques, limite_saques):
  excedeu_saldo = valor > saldo
  excedeu_limite = valor > limite
  excedeu_saques = numero_saques >= limite_saques

  if excedeu_saldo:
    print("\n--> Operação falhou! Você não tem saldo suficiente. <--")
  elif excedeu_limite:
    print("\n--> Operação falhou! O valor do saque excede o limite. <--")
  elif excedeu_saques:
    print("\n--> Operação falhou! Número máximo de saques excedido. <--")
  elif valor > 0:
    saldo -= valor
    extrato += f"Saque: R$ {valor:.2f}\n"
    numero_saques += 1
    print("\n*** Saque realizado com sucesso! ***")
  else:
    print("\n--> Operação falhou! O valor informado é inválido. <--")
  return saldo, extrato, numero_saques


def ver_extrato(saldo, /, *, extrato):
  print("\n================ EXTRATO ================")
  print("Não foram realizadas movimentações." if not extrato else extrato)
  print(f"\nSaldo: R$ {saldo:.2f}")
  print("==========================================")


def filtrar_usuario(cpf, usuarios):
  usuario_filtrado = []
  for usuario in usuarios:
    if usuario["cpf"] == cpf:
      usuario_filtrado.append(usuario)
  return usuario_filtrado[0] if len(usuario_filtrado) > 0 else None


def cadastrar_usuario(usuarios):
  cpf = input("Informe o CPF (digite apenas os números): ")
  usuario = filtrar_usuario(cpf, usuarios)
  if usuario:
    print("\n--> CPF já cadastrado! <--")
    return
  
  nome = input("Nome completo: ")
  data_nascimento = input("Data de nascimento (dd-mm-aaaa): ")
  endereco = input("Endereço (logradouro, nro - bairro - cidade/sigla estado): ")

  usuarios.append({
    "nome": nome,
    "cpf": cpf,
    "data_nascimento": data_nascimento,
    "endereco": endereco
  })
  print("\n*** Usuário cadastrado com sucesso! ***")


def cadastrar_conta(agencia, numero_conta, usuarios, contas):
  cpf = input("Informe o CPF: ")
  usuario = filtrar_usuario(cpf, usuarios)
  if usuario:
    print("\n*** Conta criada com sucesso! ***")
    contas.append({
      "agencia": agencia,
      "numero_conta": numero_conta,
      "usuario": usuario
    })
    return
  print("\n--> Usuário não encontrado! <--")


def listar_contas(contas):
  if len(contas) > 0:
    for conta in contas:
      dados = f"""
        Agência:  {conta["agencia"]}
        Conta:    {conta["numero_conta"]}
        Titular:  {conta["usuario"]["nome"]}
      """
      print("="*100)
      print(dados)
  else:
    print("\n --> Não há contas registradas! <--")


def main():
  AGENCIA = "0001"
  LIMITE_SAQUES = 3
  saldo = 0
  limite = 500
  extrato = ""
  numero_saques = 0
  usuarios = []
  contas = []

  while True:
    opcao = menu()

    if opcao == 'd':
      valor = float(input("Informe o valor do depósito: "))
      saldo, extrato = depositar(valor, saldo, extrato)
    
    elif opcao == 's':
      valor = float(input("Informe o valor do saque: "))
      saldo, extrato, numero_saques = sacar(
        valor=valor,
        saldo=saldo,
        extrato=extrato,
        limite=limite,
        numero_saques=numero_saques,
        limite_saques=LIMITE_SAQUES
      )

    elif opcao == 'e':
      ver_extrato(saldo, extrato=extrato)

    elif opcao == 'cu':
      cadastrar_usuario(usuarios)
    
    elif opcao == 'cc':
      numero_conta = len(contas) + 1
      cadastrar_conta(AGENCIA, numero_conta, usuarios, contas)

    elif opcao == 'q':
      break

    elif opcao == 'lc':
      listar_contas(contas)

    else:
      print("Operação inválida, por favor selecione novamente a operação desejada.")

main()
