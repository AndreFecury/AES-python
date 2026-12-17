"""Criptografia simétrica com AES-256-GCM e chave derivada da senha por scrypt.

Formato do texto cifrado (antes do Base64):

    versão (1 byte) | salt (16) | nonce (12) | tag (16) | texto cifrado

O salt e o nonce são aleatórios a cada criptografia, então a mesma mensagem
com a mesma senha gera um resultado diferente toda vez. A tag do GCM garante
que qualquer alteração no texto cifrado, ou uma senha errada, seja detectada.
"""

import base64
import binascii
import os
import sys

from Crypto.Cipher import AES
from Crypto.Protocol.KDF import scrypt
from Crypto.Random import get_random_bytes

VERSAO = 1
TAMANHO_SALT = 16
TAMANHO_NONCE = 12
TAMANHO_TAG = 16
TAMANHO_CHAVE = 32  # 256 bits
TAMANHO_MAXIMO_SENHA = 128

# Parâmetros do scrypt: N=2^15, r=8, p=1 usam cerca de 32 MB de memória
# e deixam cada tentativa de senha cara para quem tenta adivinhar.
SCRYPT_N = 2**15
SCRYPT_R = 8
SCRYPT_P = 1

CABECALHO = 1 + TAMANHO_SALT + TAMANHO_NONCE + TAMANHO_TAG


class ErroDeCriptografia(Exception):
    """Erro ao criptografar ou descriptografar uma mensagem."""


def _validar_senha(senha: str) -> bytes:
    if not senha:
        raise ErroDeCriptografia("A senha não pode estar vazia.")
    if len(senha) > TAMANHO_MAXIMO_SENHA:
        raise ErroDeCriptografia(
            f"A senha pode ter no máximo {TAMANHO_MAXIMO_SENHA} caracteres."
        )
    return senha.encode("utf-8")


def derivar_chave(senha: str, salt: bytes) -> bytes:
    """Transforma a senha em uma chave de 32 bytes usando scrypt."""
    return scrypt(
        _validar_senha(senha),
        salt,
        key_len=TAMANHO_CHAVE,
        N=SCRYPT_N,
        r=SCRYPT_R,
        p=SCRYPT_P,
    )


def criptografar(mensagem: str, senha: str) -> str:
    """Criptografa a mensagem e devolve o resultado em Base64."""
    if not mensagem:
        raise ErroDeCriptografia("A mensagem não pode estar vazia.")

    salt = get_random_bytes(TAMANHO_SALT)
    chave = derivar_chave(senha, salt)
    cifra = AES.new(chave, AES.MODE_GCM, nonce=get_random_bytes(TAMANHO_NONCE))
    texto_cifrado, tag = cifra.encrypt_and_digest(mensagem.encode("utf-8"))

    dados = bytes([VERSAO]) + salt + cifra.nonce + tag + texto_cifrado
    return base64.b64encode(dados).decode("ascii")


def descriptografar(texto_base64: str, senha: str) -> str:
    """Recupera a mensagem original. Falha se a senha ou o texto estiverem errados."""
    try:
        dados = base64.b64decode(texto_base64.strip(), validate=True)
    except (binascii.Error, ValueError) as erro:
        raise ErroDeCriptografia("O texto não está em Base64 válido.") from erro

    if len(dados) <= CABECALHO:
        raise ErroDeCriptografia("O texto cifrado está incompleto.")
    if dados[0] != VERSAO:
        raise ErroDeCriptografia(f"Versão de formato desconhecida: {dados[0]}.")

    inicio = 1
    salt = dados[inicio : inicio + TAMANHO_SALT]
    inicio += TAMANHO_SALT
    nonce = dados[inicio : inicio + TAMANHO_NONCE]
    inicio += TAMANHO_NONCE
    tag = dados[inicio : inicio + TAMANHO_TAG]
    texto_cifrado = dados[CABECALHO:]

    chave = derivar_chave(senha, salt)
    cifra = AES.new(chave, AES.MODE_GCM, nonce=nonce)
    try:
        mensagem = cifra.decrypt_and_verify(texto_cifrado, tag)
    except ValueError as erro:
        raise ErroDeCriptografia(
            "Não foi possível descriptografar: senha errada ou texto alterado."
        ) from erro
    return mensagem.decode("utf-8")


def gerar_senha_aleatoria() -> str:
    """Gera uma senha aleatória forte (32 bytes em Base64, 44 caracteres)."""
    return base64.b64encode(get_random_bytes(32)).decode("ascii")


def limpar_tela() -> None:
    os.system("cls" if os.name == "nt" else "clear")


def mostrar_menu() -> None:
    print("\n" + "=" * 50)
    print("SISTEMA DE CRIPTOGRAFIA AES · APS UNIP")
    print("=" * 50)
    print("1. Criptografar mensagem")
    print("2. Descriptografar mensagem")
    print("3. Gerar senha forte")
    print("4. Sair")
    print("=" * 50)


def main() -> None:
    limpar_tela()
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção (1-4): ").strip()

        try:
            if opcao == "1":
                mensagem = input("\nMensagem: ")
                senha = input(f"Senha (até {TAMANHO_MAXIMO_SENHA} caracteres): ")
                print("\nResultado (Base64):")
                print(criptografar(mensagem, senha))
            elif opcao == "2":
                texto = input("\nTexto criptografado (Base64): ")
                senha = input("Senha: ")
                print("\nMensagem original:")
                print(descriptografar(texto, senha))
            elif opcao == "3":
                print("\nSenha gerada (guarde em lugar seguro):")
                print(gerar_senha_aleatoria())
            elif opcao == "4":
                print("Saindo...")
                break
            else:
                print("Opção inválida. Escolha entre 1 e 4.")
        except ErroDeCriptografia as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPrograma interrompido pelo usuário.")
        sys.exit(130)
