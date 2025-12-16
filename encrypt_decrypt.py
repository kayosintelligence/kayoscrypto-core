#!/usr/bin/env python3
"""
EXEMPLO PRÁTICO: Criptografia de Arquivo com KayosCrypto
Demonstra uso básico para criptografar/descriptografar arquivos
"""

import sys
import os
from pathlib import Path

# Adicionar path do projeto
sys.path.insert(0, str(Path(__file__).parent))

try:
    from kayoscrypto_core import KayosCryptoFinal
    print("✅ Usando KayosCrypto Core")
except ImportError:
    print("❌ Erro: kayoscrypto_core.py não encontrado")
    sys.exit(1)

def encrypt_file(input_file: str, output_file: str, password: str):
    """Criptografa um arquivo"""
    print(f"🔐 Criptografando {input_file} -> {output_file}")

    # Ler arquivo
    with open(input_file, 'rb') as f:
        data = f.read()

    # Inicializar criptografia
    crypto = KayosCryptoFinal()

    # Criptografar
    encrypted = crypto.encrypt(data, password)

    # Salvar
    with open(output_file, 'wb') as f:
        f.write(encrypted)

    print(f"✅ Arquivo criptografado: {len(data)} bytes -> {len(encrypted)} bytes")

def decrypt_file(input_file: str, output_file: str, password: str):
    """Descriptografa um arquivo"""
    print(f"🔓 Descriptografando {input_file} -> {output_file}")

    # Ler arquivo criptografado
    with open(input_file, 'rb') as f:
        encrypted = f.read()

    # Inicializar criptografia
    crypto = KayosCryptoFinal()

    # Descriptografar
    try:
        decrypted = crypto.decrypt(encrypted, password)
        print("✅ Descriptografia bem-sucedida")
    except Exception as e:
        print(f"❌ Erro na descriptografia: {e}")
        return

    # Salvar
    with open(output_file, 'wb') as f:
        f.write(decrypted)

    print(f"✅ Arquivo descriptografado: {len(encrypted)} bytes -> {len(decrypted)} bytes")

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Exemplo prático de criptografia KayosCrypto")
    parser.add_argument("action", choices=["encrypt", "decrypt"], help="Ação: encrypt ou decrypt")
    parser.add_argument("input", help="Arquivo de entrada")
    parser.add_argument("output", help="Arquivo de saída")
    parser.add_argument("--password", help="Senha (ou será solicitada)")

    args = parser.parse_args()

    # Solicitar senha se não fornecida
    password = args.password
    if not password:
        import getpass
        password = getpass.getpass("Digite a senha: ")

    # Verificar arquivo de entrada
    if not os.path.exists(args.input):
        print(f"❌ Arquivo não encontrado: {args.input}")
        sys.exit(1)

    # Executar ação
    if args.action == "encrypt":
        encrypt_file(args.input, args.output, password)
    else:
        decrypt_file(args.input, args.output, password)

    print("🎉 Operação concluída!")