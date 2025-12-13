# Sistema de Criptografia Simétrica AES em Python

## Visão Geral

Este projeto implementa um sistema de criptografia simétrica utilizando o algoritmo **AES (Advanced Encryption Standard)** na linguagem **Python**. A aplicação permite criptografar e descriptografar mensagens textuais por meio de uma chave secreta compartilhada, com foco educacional e acadêmico.

---

## Características Técnicas

* Algoritmo: AES (Advanced Encryption Standard)
* Tamanho da chave: 256 bits (32 bytes)
* Modo de operação: CBC (Cipher Block Chaining)
* Vetor de Inicialização (IV): gerado aleatoriamente
* Padding: PKCS7
* Codificação de saída: Base64
* Biblioteca criptográfica: PyCryptodome

---

## Requisitos

* Python 3.x
* PyCryptodome

### Instalação da dependência

```bash
pip install pycryptodome
```

---

## Estrutura do Projeto

```
CriptoAES.py
README.md
```

* `CriptoAES.py`: arquivo principal contendo a implementação do sistema e a interface em modo texto.
* `README.md`: documentação técnica do projeto.

---

## Execução

Para iniciar o sistema, execute o comando abaixo no terminal:

```bash
python CriptoAES.py
```

O programa será iniciado em modo interativo via terminal.

---

## Funcionamento

Ao ser executado, o sistema apresenta um menu com as seguintes opções:

1. Criptografar mensagem
2. Descriptografar mensagem
3. Gerar chave segura
4. Sair

---

## Criptografia

* O usuário informa uma mensagem em texto plano e uma chave secreta.
* A chave é preparada internamente para 32 bytes (256 bits).
* Um IV aleatório é gerado automaticamente.
* A mensagem é criptografada utilizando AES-CBC.
* O IV é concatenado ao texto cifrado e codificado em Base64.

---

## Descriptografia

* O usuário informa o texto criptografado em Base64 e a chave secreta.
* O sistema extrai o IV dos primeiros 16 bytes.
* A descriptografia é realizada utilizando a mesma chave.
* O padding é removido e a mensagem original é recuperada.

---

## Geração de Chave Segura

* O sistema pode gerar automaticamente uma chave criptograficamente segura.
* A chave possui 32 bytes (256 bits) e é apresentada em Base64.
* Recomenda-se armazenar a chave de forma segura.

---

## Considerações de Segurança

* A confidencialidade do sistema depende do sigilo da chave.
* A utilização de IV aleatório aumenta a segurança contra ataques de repetição.
* A perda da chave inviabiliza a recuperação da mensagem original.
* Este projeto tem finalidade educacional e não deve ser utilizado diretamente em ambientes de produção.

