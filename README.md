# KayosCrypto Core

Criptografia experimental baseada em transformações geométricas.

## O que faz
- Criptografa/descriptografa arquivos com 100% reversibilidade
- Segurança baseada em permutações circulares e avalanche effect
- Performance: ~0.7-1.2 MB/s (CPU, security-first)

## Como usar

### Criptografar arquivo
```bash
python3 encrypt_decrypt.py encrypt arquivo.txt arquivo.enc --password sua_senha
```

### Descriptografar arquivo
```bash
python3 encrypt_decrypt.py decrypt arquivo.enc arquivo.txt --password sua_senha
```

### Benchmark
```bash
python3 benchmark.py
```

## Limitações
- Mais lento que AES-256 (~500x)
- Experimental, não para produção crítica
- Requer Python 3.8+

## Dependências
- numpy
- scipy

Instalar: `pip install numpy scipy`

## Licença
Proprietário (contato para uso comercial)