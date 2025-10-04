# calculadora.py
saia = ""
def adição(a,b):
    return a + b
    
def subtração(a,b):
    return a - b

def multilicação(a,b):
    return a * b

def divisão(a,b):
    if b == 0:
     return "Não oi possivel realizar a divisão por 0"
     return a / b

    def calculadora(a, b, operacao):
     if operacao == "+" or operacao.lower() == "adicao":
      resultado = adição (a, b)
     elif operacao == "-" or operacao.lower() == "subtracao":
      rsultado = subtração(a, b)
     elif operacao == "*" or operacao.lower() == "multilicação":
      resultado = multilicação(a, b)
     elif operacao == "/" or operacao.lower() == "divisao":
      resultado = divisão(a, b)
     else:
      resultado = "Operação invalida"
      return resultado
     while saida.lower() != "n":
       try:
         num1 = float(input("Digite o primeiro número:"))
         num2 = float(input("Digite o segundo número:" ))
         print ("\nOperações disponíveis:")
         print (" + ou 'adicao' ")
         print (" - ou 'subtracao' ")
         print (" * ou 'multiplicacao' ")
         print (" / ou 'divisao' ")
         operacao = input("Escolha a operação: ")

         resultado = calculadora(num1, num2, operacao)

         print("Rultado da operação:", resultado)
       except ValueError:
         print("Erro: você deve digitar apenas números. ")
         saida = input("\nDeseja continuar? (S/N): ")
         print("Programa encerrado. ")     