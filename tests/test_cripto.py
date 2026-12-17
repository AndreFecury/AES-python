import base64

import pytest

import CriptoAES as aes


def test_ida_e_volta():
    texto = aes.criptografar("mensagem secreta", "minha senha")
    assert aes.descriptografar(texto, "minha senha") == "mensagem secreta"


def test_acentos_e_emoji():
    mensagem = "Ação em Manaus às 18h 🌧️"
    assert aes.descriptografar(aes.criptografar(mensagem, "s"), "s") == mensagem


def test_mesma_entrada_gera_saidas_diferentes():
    a = aes.criptografar("igual", "senha")
    b = aes.criptografar("igual", "senha")
    assert a != b  # salt e nonce aleatórios


def test_senha_errada_falha():
    texto = aes.criptografar("segredo", "certa")
    with pytest.raises(aes.ErroDeCriptografia, match="senha errada"):
        aes.descriptografar(texto, "errada")


def test_texto_alterado_falha():
    dados = bytearray(base64.b64decode(aes.criptografar("segredo", "senha")))
    dados[-1] ^= 0x01  # muda um bit do texto cifrado
    alterado = base64.b64encode(bytes(dados)).decode()
    with pytest.raises(aes.ErroDeCriptografia, match="texto alterado"):
        aes.descriptografar(alterado, "senha")


def test_senhas_longas_usam_todos_os_caracteres():
    # Na versão antiga, a senha era cortada em 32 bytes: duas senhas que só
    # diferiam depois do 32º caractere geravam a mesma chave.
    salt = b"\x00" * aes.TAMANHO_SALT
    base = "a" * 40
    assert aes.derivar_chave(base + "1", salt) != aes.derivar_chave(base + "2", salt)


def test_chave_tem_256_bits():
    assert len(aes.derivar_chave("senha", b"\x01" * aes.TAMANHO_SALT)) == 32


@pytest.mark.parametrize("senha", ["", "x" * (aes.TAMANHO_MAXIMO_SENHA + 1)])
def test_senha_invalida(senha):
    with pytest.raises(aes.ErroDeCriptografia):
        aes.criptografar("oi", senha)


def test_mensagem_vazia():
    with pytest.raises(aes.ErroDeCriptografia):
        aes.criptografar("", "senha")


@pytest.mark.parametrize("entrada", ["não é base64!", base64.b64encode(b"curto").decode()])
def test_entrada_invalida(entrada):
    with pytest.raises(aes.ErroDeCriptografia):
        aes.descriptografar(entrada, "senha")


def test_versao_desconhecida():
    dados = bytearray(base64.b64decode(aes.criptografar("oi", "senha")))
    dados[0] = 99
    with pytest.raises(aes.ErroDeCriptografia, match="Versão"):
        aes.descriptografar(base64.b64encode(bytes(dados)).decode(), "senha")


def test_senha_gerada_tem_32_bytes():
    assert len(base64.b64decode(aes.gerar_senha_aleatoria())) == 32
