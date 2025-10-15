# Peça a média final de um aluno e exiba o resultado conforme as regras:
#  média ≥ 7 → “Aprovado”, média entre 5 e 6.9 → “Recuperação”, média < 5 → “Reprovado.”

n1 = float(input("Insira sua primeira nota: "))
n2 = float(input("Insira sua segunda nota: "))
n3 = float(input("Insira sua terceira nota: "))

media = (n1+n2+n3) / 3

print(f"Sua média é:", media)

if media >= 7:
    print("Você está aprovado.")

elif media > 5 and media < 6.9:
    print("Você está de recuperação.")

elif media < 5:
    print("Você está reprovado.")

