gasto = []

try:
    arq_gastos = open('gastos.txt', 'r')
    for i in arq_gastos:
        pedacos = i.split(' - ')
        quantidade = int(pedacos[0])
        descricao = pedacos[1]
        valor = float(pedacos[2])
        gasto.append([quantidade, descricao, valor])
    arq_gastos.close()

except FileNotFoundError:
     pass
    
while True:
    print('1 - Adicionar gastos')
    print('2 - Ver total')
    print('3 - Remover gastos')
    print('4 - Sair')

    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        cancelar_cadastro = False 
        while True:
            descricao = input('O que comprou? ').strip()
            if descricao == '0':
                cancelar_cadastro = True
                print('Cadastro cancelado! Voltou ao MENU!')
                break

            if descricao == '' or descricao.isdigit():
                print('Descrição inválida. Não deixe vazia nem digite apenas números. Tente novamente!')
            else:
                break

        if not cancelar_cadastro:

            while True:
                try: 
                    valor = input('Quanto custou? ')
                    valor = valor.replace(',', '.')
                    valor = float(valor)
                    if valor <= 0:
                        print('Valor inválido. Digite um valor maior que zero!')
                        continue
                    break

                except ValueError:
                    print('Erro: Valor incorreto. Digite apenas números e tente novamente')       

        if not cancelar_cadastro:
            while True:
                try:
                    quantidade = int(input('Quantos itens você comprou? '))
                    if quantidade == 0:
                        print('Cadastro cancelado! Voltando ao menu...')
                        cancelar_cadastro = True
                        break
                    elif quantidade <= 0:
                        print('Digite uma quantidade maior que zero!')
                        continue
                    break
                
                except ValueError:
                    print('Erro: Quantidade incorreta. Digite apenas números inteiros.')

        if not cancelar_cadastro:
            encontrado = False

            for item in gasto:
                if descricao.upper() == item[1].upper() and valor == item[2]:
                    print('Quantidade atualizada com sucesso!')
                    encontrado = True
                    item[0] += quantidade
                    break

            if not encontrado:
                gasto.append([quantidade, descricao, valor])
                print('Gasto registrado com sucesso!')
            arq_gastos = open('gastos.txt', 'w')
        
            for item in gasto:
                arq_gastos.write(f'{item[0]} - {item[1]} - {item[2]}\n')
        
            arq_gastos.close()

       
    elif opcao == '2':
        if len(gasto) == 0:
            print('Nenhum item na lista! ')
        
        else:
            TOTAL = 0
            print('\n======= EXTRATO =======')
            print(f'{"QTD":>6} {"PRODUTO":<12} {"UNITÁRIO":>11} {"SUBTOTAL":>12}')

            for item in gasto:
                subtotal = item[0] * item[2]
                valor_formatado = (f'{item[2]:.2f}')
                
                valor_formatado = valor_formatado.replace('.' , ',')
                
                subtotal_formatado = (f'{subtotal:.2f}')
                subtotal_formatado = subtotal_formatado.replace('.' , ',')
                
                print(f'{item[0]:>4} {item[1]:<12} {valor_formatado:>11} {subtotal_formatado:>12} ')
               
                TOTAL = TOTAL + subtotal
            TOTAL_formatado = (f'{TOTAL:.2f}')
            TOTAL_formatado = TOTAL_formatado.replace('.' , ',')

            print(f'O total gasto foi: R$ {TOTAL_formatado}')

    elif opcao == '3':
        if len(gasto) == 0:
            print('Nenhum item na lista!')

        else:
            for item in gasto:
                print(f'{item[0]} {item[1]}')

            remover = input('Qual produto deseja remover? ')

            encontrado = False    

            for item in gasto:
                if remover.upper() == item[1].upper():
                    print(f'Quantidade disponível: {item[0]} {item[1]}')
                    encontrado = True
                    
                    while True:
                        try:
                            qtd_remover= int(input('Quantos itens deseja remover? '))

                        except ValueError:
                            print('Erro: Valor incorreto. Digite apenas números inteiros')
                            continue
                        
                        if qtd_remover <= 0:
                            print('Número inválido. Digite um número inteiro')
                        else:
                            break

                    if qtd_remover >= item[0]:
                        qtd_disponivel = item[0]
                        gasto.remove(item)
                        
                        if qtd_disponivel == 1:
                           print('Item removido com sucesso!')

                        else:
                           print('Itens removidos com sucesso!')
                           
                    else:
                        item[0] -= qtd_remover
                        
                        if qtd_remover == 1:
                            print(f'Foi retirado {qtd_remover} item e restou {item[0]}')
                        
                        else:
                            print(f'Foram retirados {qtd_remover} itens e restaram {item[0]}')
                
                    arq_gastos = open('gastos.txt', 'w')

                    for i in gasto:
                        arq_gastos.write(f'{i[0]} - {i[1]} - {i[2]}\n')
                    arq_gastos.close()
                    break

            if encontrado == False:
                print('Produto não encontrado!')

    elif opcao == '4':
        sair = input('Você quer sair: S/N ? ').upper()
        if sair == 'S':
            break
        else:
            print('Você voltou ao MENU!')

    else:
        print('Opção inválida')