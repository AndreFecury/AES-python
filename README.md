<div align="center">

<img src="https://raw.githubusercontent.com/AndreFecury/AndreFecury/main/assets/aes.svg" width="480" alt="Criptografia AES em Python" />

# Criptografia AES em Python

Sistema de criptografia simétrica com **AES-256 em modo CBC**, com menu interativo no terminal.

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyCryptodome](https://img.shields.io/badge/PyCryptodome-AES--256-3C9A72?style=for-the-badge)
![UNIP](https://img.shields.io/badge/APS-UNIP-1D6F86?style=for-the-badge)

</div>

## Sobre

Projeto desenvolvido para a APS de Ciência da Computação (UNIP). O programa criptografa e descriptografa mensagens de texto com uma chave secreta compartilhada e também gera chaves seguras de 256 bits.

## Funcionalidades

| Opção | O que faz |
|---|---|
| 1. Criptografar | Recebe a mensagem e a chave e devolve o texto cifrado em Base64 |
| 2. Descriptografar | Recebe o texto em Base64 e a chave e recupera a mensagem original |
| 3. Gerar chave | Gera uma chave aleatória de 32 bytes (256 bits) em Base64 |
| 4. Sair | Encerra o programa |

## Como funciona

```mermaid
flowchart LR
    A[Mensagem] --> B[Padding PKCS7]
    K[Chave] --> C[Ajuste para 32 bytes]
    IV[IV aleatório de 16 bytes] --> D
    B --> D[AES-256 CBC]
    C --> D
    D --> E[IV + texto cifrado]
    E --> F[Base64]
```

- **Algoritmo:** AES com chave de 256 bits
- **Modo de operação:** CBC, com um IV novo gerado a cada criptografia
- **Padding:** PKCS7
- **Saída:** IV concatenado ao texto cifrado, codificado em Base64

## Como executar

```bash
pip install pycryptodome
python CriptoAES.py
```

## Estrutura

```
AES-python/
├── CriptoAES.py   # classe CriptografiaAES + menu do terminal
└── README.md
```

## Observações de segurança

- A segurança depende inteiramente do sigilo da chave; sem ela, a mensagem não pode ser recuperada.
- A chave digitada é completada com zeros até 32 bytes. Para uso real, o ideal seria derivá-la com uma KDF (como PBKDF2 ou scrypt).
- Projeto com fins acadêmicos, não indicado para produção.

---

<div align="center"><sub>Feito por <a href="https://github.com/AndreFecury">André Fecury</a> · Manaus, AM</sub></div>
