# controle = int(input("Digite um número: "))
# i = 0
# while i <= controle:
#   print(i)
#   i += 1
# usuario = str(input("Digite seu usuário: "))
# senha = str(input("Digite sua senha: "))
# while usuario != "admin" or senha != "1234":
#   print("Usuário ou senha incorretos!")
#   usuario = str(input("Digite seu usuário: "))
#   senha = str(input("Digite sua senha: "))
# else:
#   print(f"Bem-vindo {usuario}")
# num = int(input("Digite um número: "))
# i = 0
# while i <= 10:
#   print(f"{num} + {i} = {num * i}")
#   i += 1
# else:
#   print(f"----- Tabuada do {num} Finalizada -----")
# Resolver problema da conta do fatorial
num = int(input("Digite um número para fatorial: "))
i = num 
fat = 1
while i != 1:
  fat = fat * (i - 1)
  i -= 1
else:
  print(f"{num}! = {fat}")