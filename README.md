# Projeto_Sistema_Bancário_POO
Projeto de criação de um sistema bancário usando Python Orientado a Objetos

# Sistema Bancário com Programação Orientada a Objetos em Python

Este repositório contém a evolução de um sistema bancário desenvolvido em Python. O projeto foi dividido em duas etapas para demonstrar a transição da lógica procedural para a Orientada a Objetos (POO).

## 🚀 Objetivo
O objetivo deste projeto foi aplicar conceitos avançados de Python Orientado a Objetos, como herança, polimorfismo, encapsulamento e classes abstratas, criando um sistema funcional que simula operações bancárias reais.

## 📂 Estrutura do Repositório

* **desafio_conta_bancária_POO.py**: Contém a estruturação inicial das classes (`Conta`, `Cliente`, `PessoaFisica`, `Transacao`, etc.), focando na arquitetura e regras de negócio. [Clique aqui para acessar o arquivo](desafio_conta_bancária_POO.py)

* **desafio_conta_bancária_POO_parte_2.py**: Versão completa e integrada, que inclui uma interface de usuário via terminal (Menu) e a orquestração entre os objetos e as funções de gerenciamento. [Clique aqui para acessar o arquivo](desafio_conta_bancária_POO_parte_2.py)

  OBS: Essa versão foi feita com base na explicação da resolução disponibilizada no curso

## 🛠️ Tecnologias e Conceitos Aplicados

* **Linguagem:** Python 3.x
* **Encapsulamento:** Uso de atributos privados (`_saldo`, `_contas`) e propriedades (`@property`) para proteger os dados.
* **Herança e Polimorfismo:** Classes `PessoaFisica` herdando de `Cliente` e `ContaCorrente` especializando a classe `Conta`.
* **Abstração:** Uso da classe abstrata `Transacao` para definir o contrato de depósitos e saques.
* **Composição:** A classe `Conta` possui um `Historico` que armazena várias `Transacoes`.

## ⚙️ Como executar

1.  Certifique-se de ter o Python instalado em sua máquina.
2.  Faça o download do arquivo `desafio_conta_bancária_POO_parte_2.py`.
3.  Execute o arquivo no terminal:
    ```bash
    python desafio_conta_bancária_POO_parte_2.py
    ```
4.  Siga as instruções do menu para criar usuários, abrir contas e realizar operações.

---
Projeto desenvolvido como parte do desafio de código do curso Bootcamp de python da DIO com a Luizalabs.
