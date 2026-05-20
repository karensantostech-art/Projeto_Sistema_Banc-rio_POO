from abc import ABC, abstractmethod, abstractproperty

class Conta:
    def __init__(self, saldo: float, numero: int, agencia: str, cliente: 'Cliente', historico: 'Historico'):
        self._saldo = float(saldo)
        self._numero = numero
        self._agencia = agencia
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
            print(f'Depósito de R${valor} realizado com sucesso!')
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
            print(f'Saque de R${valor} realizado com sucesso!')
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
