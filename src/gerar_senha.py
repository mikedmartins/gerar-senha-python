"""Gera senhas aleatórias no terminal, com tamanho e complexidade escolhidos pelo usuário."""

import secrets
import string

OPCOES = {
    1: ("Somente letras minúsculas", string.ascii_lowercase),
    2: ("Letras minúsculas e maiúsculas", string.ascii_letters),
    3: ("Letras e números", string.ascii_letters + string.digits),
    4: ("Letras, números e caracteres especiais", string.ascii_letters + string.digits + string.punctuation),
}


def gerar_senha(tamanho: int, tipo: int) -> str:
    if tamanho < 1:
        raise ValueError("O tamanho precisa ser maior que zero.")
    if tipo not in OPCOES:
        raise ValueError("Tipo de senha inválido.")
    caracteres = OPCOES[tipo][1]
    return "".join(secrets.choice(caracteres) for _ in range(tamanho))


def ler_inteiro(mensagem: str) -> int:
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Digite um número inteiro.")


def main() -> None:
    tamanho = ler_inteiro("Digite a quantidade de caracteres da senha: ")
    for numero, (descricao, _) in OPCOES.items():
        print(f"Digite {numero} para {descricao.lower()}")

    while True:
        tipo = ler_inteiro("Opção: ")
        try:
            print(gerar_senha(tamanho, tipo))
            break
        except ValueError as erro:
            print(erro)
            if tamanho < 1:
                tamanho = ler_inteiro("Digite a quantidade de caracteres da senha: ")


if __name__ == "__main__":
    main()
