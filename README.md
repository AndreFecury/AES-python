<div align="center">

<img src="https://raw.githubusercontent.com/AndreFecury/AndreFecury/main/assets/aes.svg" width="480" alt="Criptografia AES em Python" />

# Criptografia AES em Python

Criptografia simétrica com **AES-256-GCM** e chave derivada da senha por **scrypt**, com menu no terminal.

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyCryptodome](https://img.shields.io/badge/PyCryptodome-AES--GCM-3C9A72?style=for-the-badge)
![UNIP](https://img.shields.io/badge/APS-UNIP-1D6F86?style=for-the-badge)
[![testes](https://github.com/AndreFecury/AES-python/actions/workflows/testes.yml/badge.svg)](https://github.com/AndreFecury/AES-python/actions/workflows/testes.yml)

</div>

## Sobre

Projeto da APS de Ciência da Computação (UNIP). O programa criptografa e descriptografa mensagens de texto com uma senha e gera senhas fortes.

## Funcionalidades

| Opção | O que faz |
|---|---|
| 1. Criptografar | Recebe a mensagem e a senha e devolve o texto cifrado em Base64 |
| 2. Descriptografar | Recebe o texto em Base64 e a senha e recupera a mensagem original |
| 3. Gerar senha forte | Gera 32 bytes aleatórios em Base64 |
| 4. Sair | Encerra o programa |

## Como funciona

```mermaid
flowchart LR
    S[Senha] --> K[scrypt + salt aleatório]
    K --> D[AES-256-GCM]
    M[Mensagem] --> D
    N[Nonce aleatório] --> D
    D --> E[versão + salt + nonce + tag + texto cifrado]
    E --> F[Base64]
```

- **Chave:** derivada da senha com scrypt (N=2^15, r=8, p=1) e um salt aleatório de 16 bytes. Adivinhar senhas fica caro, e a mesma senha gera chaves diferentes a cada mensagem.
- **Cifra:** AES-256 no modo GCM, com nonce aleatório de 12 bytes.
- **Integridade:** a tag de 16 bytes do GCM detecta senha errada e qualquer alteração no texto cifrado.
- **Formato:** um byte de versão na frente, para o formato poder mudar no futuro sem quebrar textos antigos.

### O que mudou em relação à primeira versão

A primeira versão completava a senha com zeros até 32 bytes e usava AES-CBC sem autenticação. Isso tinha três problemas: senhas fracas viravam chaves fracas, os caracteres depois do 32º eram ignorados e uma alteração no texto cifrado não era detectada. A versão atual corrige os três, e os testes cobrem cada um deles.

## Como executar

```bash
pip install -r requirements.txt
python CriptoAES.py
```

## Testes

```bash
pip install -r requirements-dev.txt
pytest
```

Os testes rodam no GitHub Actions a cada push, com Python 3.10 e 3.12.

## Estrutura

```
AES-python/
├── CriptoAES.py            # funções de criptografia + menu do terminal
├── tests/test_cripto.py    # testes com pytest
├── requirements.txt
├── requirements-dev.txt
└── .github/workflows/testes.yml
```

## Aviso

Este é um projeto de estudo. Para proteger dados reais, use bibliotecas e ferramentas já auditadas.
