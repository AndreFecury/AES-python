import os
os.system ('cls')

import base64
import sys

# Verifica se as bibliotecas necessarias estao instaladas
try:
    from Crypto.Cipher import AES
    from Crypto.Util.Padding import pad, unpad
    from Crypto.Random import get_random_bytes
    print("Bibliotecas criptograficas carregadas.")
except ImportError:
    print("Bibliotecas criptograficas nao encontradas!")
    print("Para instalar, execute no terminal: pip install pycryptodome")
    sys.exit(1)

class CriptografiaAES:
    def __init__(self):
        self.tamanho_bloco = 16  # Tamanho do bloco AES
    
    def preparar_chave(self, chave):
        """
        Prepara a chave para usar no AES
        """
        if not chave:
            raise ValueError("A chave nao pode estar vazia!")
        
        # Converte a chave para bytes
        chave_bytes = chave.encode('utf-8')
        
        # Limita a 128 caracteres como solicitado
        if len(chave_bytes) > 128:
            chave_bytes = chave_bytes[:128]
            print("Aviso: Chave foi reduzida para 128 caracteres")
        
        # AES precisa de chaves de 16, 24 ou 32 bytes
        # usar 32 bytes (256 bits) para mais seguranca
        if len(chave_bytes) < 32:
            # Se for menor, completa com zeros
            chave_bytes = chave_bytes.ljust(32, b'\0')
        else:
            # Se for maior, corta para 32 bytes
            chave_bytes = chave_bytes[:32]
        
        return chave_bytes
    
    def criptografar(self, mensagem, chave):
        """
        Criptografa uma mensagem usando AES
        """
        try:
            # Prepara a chave
            chave_bytes = self.preparar_chave(chave)
            
            # Gera um vetor de inicializacao aleatorio
            iv = get_random_bytes(self.tamanho_bloco)
            
            # Cria o objeto AES
            cipher = AES.new(chave_bytes, AES.MODE_CBC, iv)
            
            # Converte a mensagem para bytes e aplica padding
            mensagem_bytes = mensagem.encode('utf-8')
            mensagem_com_padding = pad(mensagem_bytes, self.tamanho_bloco)
            
            # Criptografa
            texto_criptografado = cipher.encrypt(mensagem_com_padding)
            
            # Combina IV com texto criptografado e converte para base64
            resultado = iv + texto_criptografado
            return base64.b64encode(resultado).decode('utf-8')
            
        except Exception as e:
            raise Exception(f"Erro ao criptografar: {str(e)}")
    
    def descriptografar(self, texto_criptografado, chave):
        """
        Descriptografa uma mensagem usando AES
        """
        try:
            # Prepara a chave
            chave_bytes = self.preparar_chave(chave)
            
            # Decodifica do base64
            dados = base64.b64decode(texto_criptografado)
            
            # Separa o IV (primeiros 16 bytes) do texto criptografado
            iv = dados[:self.tamanho_bloco]
            texto_cifrado = dados[self.tamanho_bloco:]
            
            # Cria o objeto AES para descriptografia
            cipher = AES.new(chave_bytes, AES.MODE_CBC, iv)
            
            # Descriptografa e remove o padding
            texto_descriptografado = unpad(cipher.decrypt(texto_cifrado), self.tamanho_bloco)
            
            return texto_descriptografado.decode('utf-8')
            
        except Exception as e:
            raise Exception(f"Erro ao descriptografar: {str(e)}")
    
    def gerar_chave_aleatoria(self):
        """
        Gera uma chave aleatoria segura
        """
        return base64.b64encode(get_random_bytes(32)).decode('utf-8')

def mostrar_menu():
    print("\n" + "=" * 50)
    print("SISTEMA DE CRIPTOGRAFIA AES APS UNIP")
    print("=" * 50)
    print("1. Criptografar mensagem")
    print("2. Descriptografar mensagem")
    print("3. Gerar chave segura")
    print("4. Sair")
    print("=" * 50)

def main():
    sistema = CriptografiaAES()
    
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opcao (1-4): ").strip()
        
        if opcao == "1":
            print("\n--- Criptografar Mensagem ---")
            mensagem = input("Digite a mensagem para criptografar: ")
            if not mensagem:
                print("Erro: A mensagem nao pode estar vazia!")
                continue
            
            chave = input("Digite a chave (ate 128 caracteres): ")
            if not chave:
                print("Erro: A chave nao pode estar vazia!")
                continue
            
            try:
                resultado = sistema.criptografar(mensagem, chave)
                print("\nMensagem criptografada com sucesso!")
                print("Resultado (em base64):")
                print(resultado)
            except Exception as e:
                print(f"Erro: {e}")
        
        elif opcao == "2":
            print("\n--- Descriptografar Mensagem ---")
            texto_criptografado = input("Digite o texto criptografado: ")
            if not texto_criptografado:
                print("Erro: O texto criptografado nao pode estar vazio!")
                continue
            
            chave = input("Digite a chave: ")
            if not chave:
                print("Erro: A chave nao pode estar vazia!")
                continue
            
            try:
                resultado = sistema.descriptografar(texto_criptografado, chave)
                print("\nMensagem descriptografada com sucesso!")
                print("Texto original:")
                print(resultado)
            except Exception as e:
                print(f"Erro: {e}")
                print("Verifique se a chave esta correta.")
        
        elif opcao == "3":
            print("\n--- Gerar Chave Segura ---")
            chave_aleatoria = sistema.gerar_chave_aleatoria()
            print("Chave segura gerada (guarde em lugar seguro):")
            print(chave_aleatoria)
            print("Esta chave tem 32 bytes (256 bits) de comprimento.")
        
        elif opcao == "4":
            print("Saindo do sistema...")
            break
        
        else:
            print("Opcao invalida! Escolha entre 1 e 4.")

# Executa o programa
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nPrograma interrompido pelo usuario.")
    except Exception as e:
        print(f"Erro inesperado: {e}")