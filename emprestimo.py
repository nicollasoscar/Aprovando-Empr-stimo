casa = float(input('Qual o valor da casa?: R$ '))
salario = float(input('Sálario?: R$ '))
anos = int(input('Quantos anos de financiamento?: '))

prestacao = casa / (anos * 12)
minimo = salario * 30 / 100

print('O valor da prestação será de R$:{:.2f}'.format(prestacao),)
if prestacao <= minimo:
    print('\033[1;32mEmpréstimo APROVADO!\033[m')
else:
    print('\033[1;31mNão aprovado.\033[m')


