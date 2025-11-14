# Criando variavel de saída!
saida = ''

#agora fazendo as funções
def adicao(numero1, numero2):
    return numero1 + numero2
#
def subtracao(numero1, numero2):
    return numero1 - numero2
#
def multiplicacao(numero1, numero2):
    return numero1 * numero2
#
def divisao(numero1, numero2):
    if numero2 == 0:
        return "não é possivel realizar a divisão pelo numero 0"
    return numero1 / numero2

#criando a calculadora
def calculadora(numero1, numero2, operador):
    #soma
    if  operador == "+" or operador.lower() == 'adicao' or operador.lower() == 'adição':
        resultado = adicao(numero1, numero2)
    #subtração
    elif  operador == "-" or operador.lower() == 'subtracao' or operador.lower() == 'subtração':
        resultado = subtracao(numero1, numero2)
    #multiplicação
    elif  operador == "*" or operador.lower() == 'multiplicacao' or operador.lower() == 'multiplicação':
        resultado = subtracao(numero1, numero2)
    #divisão
    elif  operador == "/" or operador.lower() == 'divisao' or operador.lower() == 'divisão':
        resultado = divisao(numero1, numero2)
    else:
        resultado = "Operação invalida"
    #retornando resposta
    return resultado    

# -------------------------------
# deixando interativo com o while
# -------------------------------

while saida != 'n':
    #pedindo o primeiro numero
    entrada1 = input("Digite o primeiro número: ").strip() #strip remove os espaços, para evitar erros
    try:
        numero1 = float(entrada1) #confirmando que converta em numeros inteiros ou decimais
    except ValueError: #é para capturar entradas erradas como "abc"
        print("Entrada de número incorreta, por favor digite novamente")
        # volta ao ínicio, para pedir tudo denovo!
        continue
    entrada2 = input("Digite o segundo número: ").strip() #strip remove os espaços, para evitar erros
    try:
        numero2 = float(entrada2) #confirmando que converta em numeros inteiros ou decimais
    except ValueError: #é para capturar entradas erradas como "abc"
        print("Segunda Entrada de número incorreta, por favor digite novamente")
        # volta ao ínicio, para pedir tudo denovo!
        continue
    
    #agora pede a operação !
    operacao = input(
        "Escolha uma operação (+, -, *, /) ou o nome (adicao, subracao, multiplicacao, divisao): "
    ).strip()

    #chama a função da calculadora
    resultado =calculadora(numero1, numero2, operacao)

    #mostrando os resultados
    print("O resultado de sua conta é:", resultado)

    #perguntando se o usuário quer parar a calculadora
    saida = input("Deseja Continuar (S/N): ").strip().lower() #tirar espaços e letras maiusculas
    if saida == 'n':
        print("Encerrando a calculadora. Até mais!")
    else:
        #limpa a saida para continuar diferente de 'n', para reiniciar e voltar
        saida = ""
