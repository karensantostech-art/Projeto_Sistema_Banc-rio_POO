from abc import ABC, abstractmethod, abstractproperty
import textwrap

class Conta:
    def __init__(self, saldo: float, numero: int, agencia: str, cliente: 'Cliente', historico: 'Historico'):
        self._saldo = float(saldo)
        self._numero = numero
        self._agencia = '0001'
        self._cliente = cliente
        self._historico = historico


    @property
    def saldo(self):
        return self._saldo


    @property
    def numero(self):
        return self._numero


    @property
    def agencia(self):
        return self._agencia

    
    @property
    def cliente(self):
        return self._cliente


    @property
    def historico(self):
        return self._historico


    @classmethod
    def nova_conta(cls, cliente, numero, agencia):
        return cls(0, numero, agencia, cliente, Historico())


    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f'Depósito de R${valor:.2f} realizado com sucesso!')
            return True

        else:
            print('Houve uma falha no processo de depositar, tente novamente.')
            return False


    def sacar(self, valor):
        if valor > 0 and valor <= self.saldo:
            self._saldo -= valor
            print(f'Saque de R${valor} realizado com sucesso!')
            return True

        elif valor < 0:
            print('Operação falhou! O valor informado é inválido.')
            return False


class ContaCorrente(Conta):
    def __init__(self, saldo, numero, agencia, cliente, historico, limite=500 , limite_saques=3):
        super().__init__(saldo, numero, agencia, cliente, historico)
        self.numero_saques = 0
        self._limite = limite
        self._limite_saques = limite_saques


    def sacar(self, valor):
        excedeu_saldo = valor > self._saldo
        excedeu_limite = valor > self._limite
        excedeu_saques = self.numero_saques >= self._limite_saques
        if excedeu_saldo:
            print('Houve uma falha no processo de sacar, Saldo Insuficiente.')

        elif excedeu_limite:
            print('Houve uma falha no processo de sacar, O valor do saque excede o limite.')

        elif excedeu_saques:
            print('Houve uma falha no processo de sacar, Número máximo de saques excedido.')

        elif valor > 0:
            self._saldo -= valor
            self.numero_saques += 1
            print(f'Saque de R${valor:.2f} realizado com sucesso!')
            return True
        else:
            print('Operação falhou! O valor informado é inválido.')
        return False


class Transacao(ABC):
    @abstractmethod
    def registrar(self, conta: Conta):
        ...


class Deposito(Transacao):
        def __init__(self, valor):
            self._valor = valor


        @property
        def valor(self):
            return self._valor


        def registrar(self, conta):
            sucesso = conta.depositar(self._valor)
            if sucesso:
                conta.historico.adicionar_transacao(self)


class Saque(Transacao):
        def __init__(self, valor):
            self._valor = valor

        @property
        def valor(self):
            return self._valor


        def registrar(self, conta):
            sucesso = conta.sacar(self._valor)
            if sucesso:
                conta.historico.adicionar_transacao(self)


class Historico:
    def __init__(self):
        self._transacoes = []


    @property
    def transacoes(self):
        return self._transacoes


    def adicionar_transacao(self, transacao: Transacao):
        self._transacoes.append(transacao)


class Cliente:
    def __init__(self, endereco):
        self._endereco = endereco
        self._contas = []

    @property
    def contas(self):
        return self._contas


class PessoaFisica(Cliente):
    def __init__(self, endereco, cpf, nome, data_nascimento):
        super().__init__(endereco)
        self.cpf = cpf
        self.nome = nome
        self.data_nascimento = data_nascimento


    def realizar_transacao(self, conta: Conta, transacao: Transacao):
        transacao.registrar(conta)


    def adicionar_conta(self, conta: Conta):
       self._contas.append(conta)


def menu():
    menu = """\n
    ================ MENU ================
    [1]\tDepositar
    [2]\tSacar
    [3]\tExtrato
    [4]\tNova conta
    [5]\tListar contas
    [6]\tNovo usuário
    [0]\tSair
    ======================================
    => """
    return input(textwrap.dedent(menu))


def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [cliente for cliente in usuarios if cliente.cpf == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None


def recuperar_conta_cliente(cliente):
    if not cliente.contas:
        print('@@@ Cliente não possui uma conta :( @@@')
        return

    return cliente.contas[0]


def depositar(clientes):
    cpf = input('Digite seu CPF: ')
    cliente = filtrar_usuario(cpf, clientes)
    if not cliente:
        print('@@@ Cliente não encontrado :( @@@')
        return

    valor = float(input('Digite o valor do depósito: '))
    transacao = Deposito(valor)

    conta = recuperar_conta_cliente(cliente)
    if not conta:
        return

    cliente.realizar_transacao(conta, transacao)


def sacar(clientes):
    cpf = input('Digite seu CPF: ')
    cliente = filtrar_usuario(cpf, clientes)
    if not cliente:
        print('@@@ Cliente não encontrado :( @@@')
        return

    valor = float(input('Digite o valor do saque: '))
    transacao = Saque(valor)

    conta = recuperar_conta_cliente(cliente)
    if not conta:
        return

    cliente.realizar_transacao(conta, transacao)


def exibir_extrato(clientes):
    cpf = input('Digite seu CPF: ')
    cliente = filtrar_usuario(cpf, clientes)
    if not cliente:
        print('@@@ Cliente não encontrado :( @@@')
        return
    conta = recuperar_conta_cliente(cliente)
    if not conta:
        return

    print("\n================ EXTRATO ================")
    transacoes = conta.historico.transacoes
    extrato = ""
    if not transacoes:
        extrato = 'Nenhum tipo de transação realizado'
    else:
        for transacao in transacoes:
            print(f'{transacao.__class__.__name__}: R${transacao.valor:.2f}')

    print(extrato)
    print(f'Saldo: R${conta.saldo:.2f}')
    print('='*41)


def criar_usuario(usuarios):
    cpf = input("Digite seu CPF (somente número): ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n@@@ Já existe usuário com esse CPF! @@@")
        return

    nome = input("Nome completo: ")
    data_nascimento = input("Data de nascimento (dd-mm-aaaa): ")
    endereco = input("Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ")

    cliente = PessoaFisica(endereco=endereco, cpf=cpf, nome=nome, data_nascimento=data_nascimento)

    usuarios.append(cliente)
    print("=== Usuário criado com sucesso! ===")


def criar_conta(numero_conta, clientes, contas):
    cpf = input("Informe o CPF do usuário: ")
    usuario = filtrar_usuario(cpf, clientes)

    if not usuario:
        print('@@@ Cliente não encontrado, fluxo de criação de conta encerrado! :( @@@')
        return

    conta = ContaCorrente.nova_conta(cliente=usuario, numero =numero_conta, agencia='0001')

    contas.append(conta)
    usuario.adicionar_conta(conta)


def listar_contas(contas):
    for conta in contas:
        linha = f"""\
            Agência:\t{conta.agencia}
            C/C:\t\t{conta.numero}
            Titular:\t{conta.cliente.nome}
        """
        print("=" * 100)
        print(textwrap.dedent(linha))


def main():

    clientes = []
    contas = []

    while True:
        opcao = menu()

        if opcao == "1":
            depositar(clientes)

        elif opcao == "2":
            sacar(clientes)

        elif opcao == "3":
            exibir_extrato(clientes)

        elif opcao == "4":
            numero_conta = len(contas) + 1
            criar_conta(numero_conta, clientes, contas)

        elif opcao == "5":
            listar_contas(contas)

        elif opcao == "6":
            criar_usuario(clientes)


        elif opcao == "0":
            break

        else:
            print("Operação inválida, por favor selecione novamente a operação desejada.")

main()
