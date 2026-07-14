"""Aula 3 - Data Type Conversion / Mathematical Operations /
Operador Precedence / Round Function) / Augmented Assignment Operator."""

"""1. Conversão de Tipo de Dado"""

"""conversão de String para Integer"""
#print("123" + "456")
#print(int("123") + int("456"))

""" Conversão de String para Float"""
#price = "19.99" #String
#print(float(price) * 2)

"""Função input(), sempre retorna um string"""
# age = input("How old are you? ")
# print(type(age))
# print(type(float(age)))

"""Em Python, so é possível concatenar string com string"""
#points = 2
#print("Your score is " + str(points)) # concatenação com string
#print(f"Your score is {points}")  # relembrando o f-string

"""
Coding Exercise 2: Faça essa linha de código rodar sem erros:
#print("Number of letters in your name: " + len(input("enter your name: ")))
obs: Não esqueça de usar variáveis! 
"""

""""Solução do aluno"""
#print("Number of letters in your name: " + len(input("enter your name: ")))

"""
Exercise 1 (PCEP): Qual é a saída esperada para o seguinte código, caso o 
usuário digite 2 e 4?

x = int(input())
y = int(input())
print(x + y)

( ) 4.

( ) 6.

( ) 24.

( ) 2.
"""

"""2. Principais Operações Matemáticas"""

"""Adição"""
# print(123 + 123)

# idade = [11, 23, 35]
# print(sum(idade))

"""Subtração"""
# print(7 - 3) 

"""Multiplicação"""
# print(3 * 2) 

"""True Division"""
# print(6 / 2) # Sempre retorna um número decimal.

"""Floor Division"""
# print(5 // 2) # Retorna apenas a parte inteira da divisão. O valor é arredondado para baixo.

"""Módulo"""
# print(5 % 2) 

"""Potência"""
# print(2**3) 
# print(pow(2, 3))

"""
Precedência das Operações
1. ()
2. **
3. * and /
4. + and -
"""

"""
Exercício 1: Qual é a saída desse código:
print(3 / 3 + 3 * 3 - 3)
"""

"""Solução do Aluno"""


"""
Exercise 2 (PCEP): What is the expected output of the following code?
print(1 / 1)

( ) This can not be evaluated.
( ) This can not be predicted.
( ) This can not be predicted.
( ) 1.0.
( ) 1.
"""
"""
Exercise 3 (PCEP): The ** operator ...
( ) does not exist.
( ) performs duplicated multiplication.
( ) performs exponentiation.
( ) performs floating-point multiplication.
"""

"""3. Função round( )"""

# print(round(3.9))
# print(round(3.2))
# print(round(3.5))
# print(round(4.21234, 2))

"""
Exercise 4 (PCEP): You want to write a programm that asks the user for a value. 
For the rest of the programm you need a whole number, even if the user enters a decimal value.
What would you have to write?

( ) num = float(input('How many do you need?'))
( ) num = str(input('How many do you need?'))
( ) num = int('How many do you need?')
( ) num = int(float(input('How many do you need?')))
"""

"""4. Operador de Atribuição Composta (+=, -=, *=, /=)"""

"""Operador +="""
# score = 1
# score += 2
# print(score)

"""Operador -="""
# score = 1
# score -= 2
# print(score)

"""Operador *="""
# score = 2
# score *= 3
# print(score)

"""Operador /="""
# score = 6
# score /= 3
# print(score)

"""
Exercise 5 (PCEP): What is the result of the following code?

# x = 7
# y = x % 2
# y += 1
# print(y)

# ( ) 1.
# ( ) 5.
# ( ) 3.
# ( ) 2.
"""
"""
Exercício de Código 4: Calculadora de Média de Notas. A média é usada para encontrar o resultado 
típico de várias provas. Esta é a fórmula usada para calculá-la:
"a média é igual à soma das notas dividida pelo número de provas."
- Converta esta frase em código e imprima o resultado:
- Considere a seguinte lista de notas: notas = [7, 8, 9, 6, 10]. Ou, se preferir, peça ao usuário 
as suas notas.
"""

"""Solução do aluno"""

"""
Exercício de Código 5: Você foi a uma loja e comprou vários itens.
Esta é a fórmula usada para calcular o preço total:
"o preço total é igual ao preço de um item multiplicado pela quantidade, mais a taxa de entrega."
- Converta esta frase em código e imprima o resultado.
- Considere a declaração das seguintes variáveis e respectivos preços. Ou, se preferir, peça ao usuário os valores:
preco_item = 25
quantidade = 3
taxa_entrega = 10
"""

"""Solução do aluno"""


"""
Exercise 6: Which of these lines of code will give you an error:

A. ( ) 
name = input("What is your name: ")
print(f"Hello, {name}")

B. ( )
name = input("What is your name: ")
print("Hello, " + name)

C. ( )
age = 12
print(f"You are {age} years old")

D. (X)
age = 12
print("You are " + age + " years old")
"""

"""Projeto da Aula 3. Você e seus amigos pediram uma pizza para dividir.
O grupo decidiu adicionar uma pequena porcentagem extra para cobrir o custo da entrega.
Crie um programa que calcule quanto cada pessoa deve pagar.

Instruções
1. Pergunte ao usuário qual foi o preço total do pedido. (float)
2. Pergunte ao usuário qual porcentagem extra ele gostaria de adicionar para a entrega. (int)
3. Pergunte ao usuário quantas pessoas vão dividir a conta. (int)
4. Calcule quanto cada pessoa deve pagar.
5. Exiba o resultado final formatado com 2 casas decimais.

Requisitos
1. Faça ao usuário as perguntas mostradas no programa.
2. Use múltiplas variáveis para armazenar os valores digitados pelo usuário.
3. Realize operações matemáticas usando os valores digitados.
4. Use uma f-string para exibir o resultado final.

Exemplo de interação:
- Bem-vindo à calculadora de rachar pizza!
- Qual foi o preço total do pedido de pizza? 90
- Qual porcentagem extra você gostaria de adicionar para a entrega? 10
- Quantas pessoas vão dividir a conta? 5
- Cada pessoa deve pagar: 19.80

Fonte de pesquisa:
https://www.w3schools.com/python/default.asp
https://www.w3schools.com/python/
"""

"""Solução do aluno"""

print("Bem-vindo à calculadora de rachar pizza!")

preco_total = float(input("Qual foi o preço total do pedido de pizza? "))
porcentagem_entrega = int(input("Qual porcentagem extra você gostaria de adicionar para a entrega? "))
numero_pessoas = int(input("Quantas pessoas vão dividir a conta? "))

preco_com_entrega = preco_total + (preco_total * porcentagem_entrega / 100)
valor_por_pessoa = preco_com_entrega / numero_pessoas

print(f"Cada pessoa deve pagar: {valor_por_pessoa:.2f}")