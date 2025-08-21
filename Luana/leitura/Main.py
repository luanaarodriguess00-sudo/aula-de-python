def main():

    altura =float (input  (" digite a sua altura: "))
    idade =int (input ("digite a sua idade: "))
    isCasado = input ("vc é casado?: ")
    sexo = input("digite seu sexo: ")
    nome = input("digite seu nome: ")
    peso = float(input("digite seu peso: "))
    cpf =input("digite seu cpf: ")

    print("o ", nome, " mede ", altura, "m de altura tem " ,idade, "anos de idade") 
    print("É do sexo",sexo,",pesa" ,peso,"e seu cpf é:",cpf)
    if isCasado  == "S" or isCasado =="s":
        print("o ", nome, "é casado")
    else:
        print("o",nome, "nao é casado")


    return 0
main ()