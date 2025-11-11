# Desafio 01 - Sistema Bancário

Este projeto faz parte do **[1º Desafio do Bootcamp Luizalabs na DIO](https://www.dio.me/bootcamp/luizalabs-back-end-com-python)**. O objetivo é **modularizar** o sistema bancário criado anteriormente, separando as operações em funções e adicionando novas funcionalidades de cadastro de usuários e contas.


## Objetivo do Desafio

* Refatorar o código para usar funções nas operações de:
  * Saque
  * Depósito
  * Extrato
* Criar novas funções para:
  * Cadastrar usuário (Cliente)
  * Cadastrar Conta Corrente
* Tornar o código mais organizado, modular e reutilizável.


## Regras e Detalhes Técnicos

* As funções devem usar diferentes formas de passagem de argumentos:
  * ` saque() ` → argumentos por nome (keyword only)
  * ` deposito() ` → argumentos por posição (positional only)
  * ` extrato() ` → argumentos mistos (posicional e nomeado)
* O CPF deve ser único por usuário.
* O número da conta é sequencial e a agência é fixa: 0001.
* Um usuário pode ter mais de uma conta, mas cada conta pertence a somente um usuário.


## Estrutura do Sistema

#### Usuário

* Nome completo
* Data de nascimento
* CPF (somente números)
* Endereço no formato: ` logradouro, número - bairro - cidade/sigla `

#### Conta

* Agência
* Número da conta
* Usuário vinculado


## Como Executar o Projeto

1. Certifique-se de ter o Python 3 instalado em sua máquina.
2. Clone este repositório:
  ` git clone https://github.com/Makson19/desafio01-luizalabs-bootcamp.git `

3. Acesse a pasta do projeto:
  ` cd desafio01-luizalabs-bootcamp `

4. Execute o arquivo principal:
  ` python desafio01.py `
