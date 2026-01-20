frase = input("digite alguma coisa aqui: ")
letras = 0
for caractere in frase:
  if caractere.isalpha():
   letras = letras + 1
print(f"a frase posue {letras} letras.")