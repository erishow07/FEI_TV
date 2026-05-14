import os
import time
user_atual = '' # Definido como vazio para ser preenchido depois quando usuário logar


# Dicionário do catálogo (Fica mais fácil de acessar os titulos e deixa o código mais limpo visualmente)
catalogo = {
    1:  {'nome': 'INTERESTELAR',           'ano': 2014, 'duracao': '169 min',       'likes': 65},
    2:  {'nome': 'SPEED RACER',            'ano': 2008, 'duracao': '135 min',       'likes': 39},
    3:  {'nome': 'THE LAST OF US',         'ano': 2023, 'duracao': '2 TEMPORADAS',  'likes': 38},
    4:  {'nome': 'F1: O FILME',            'ano': 2025, 'duracao': '140 min',       'likes': 46},
    5:  {'nome': 'SHAMELESS',              'ano': 2011, 'duracao': '11 TEMPORADAS', 'likes': 30},
    6:  {'nome': 'INVENCÍVEL',             'ano': 2021, 'duracao': '4 TEMPORADAS',  'likes': 49},
    7:  {'nome': 'THE BOYS',               'ano': 2019, 'duracao': '5 TEMPORADAS',  'likes': 53},
    8:  {'nome': 'DEVORADORES DE ESTRELAS','ano': 2026, 'duracao': '156 min',       'likes': 50},
    9:  {'nome': 'DEXTER',                 'ano': 2006, 'duracao': '11 TEMPORADAS', 'likes': 44},
    10: {'nome': 'NEED FOR SPEED',         'ano': 2014, 'duracao': '132 min',       'likes': 28},
}

#----------------------------------------------FUNÇÕES PARA A PARTE LÓGICA-----------------------------------------------
#as funções são majoritariamente construidas para retornar sim ou não, isso tornou mais fácil meu pensamento na hora de montar a lógica(principalmente para verificar o usuário)

#logo bonita
def logo():
    print()
    print('  ╔══════════════════════════════════════════════════════════╗')
    print('  ║                                                          ║')
    print('  ║  ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄  ║')
    print('  ║  █                                                    █  ║')
    print('  ║  █             F  E  I • • • T  V ®                   █  ║')
    print('  ║  █             ─ ─ ─ ─ ─ ─ ─ ─ ─ ─ ─                  █  ║')
    print('  ║  █                                                    █  ║')
    print('  ║  █     O melhor do entretenimento a um clique.        █  ║')
    print('  ║  █                                                    █  ║')
    print('  ║  ▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀  ║')
    print('  ║                                                          ║')
    print('  ╚══════════════════════════════════════════════════════════╝')
    print()

# usado através do import os para limpar o terminal
def reset():
    os.system('cls' if os.name == 'nt' else 'clear')


def nova_conta():
    print('--- CADASTRO ---')
    nome = input('Crie um nome de usuário: ')
    senha = input('Crie uma senha (Apenas Letras e Números!!): ')
    if user_check(nome): #função criada para analisar no arquivo txt para verificar se o nome de usuário já existe
        print('Esse usuário já existe!')
        time.sleep(2)
    else:
        salvar_usuario(nome, senha) #salva usuário no arquivo txt
        print('Usuário cadastrado com sucesso!')
        print('Vamos prosseguir para o login!')
        time.sleep(3)
        reset()
        login()


def user_check(nome):
    if os.path.exists('data_base.txt'): #cria o arquivo caso ele não exista
        with open('data_base.txt', 'r', encoding='utf-8') as arquivo:
            for linha in arquivo: #lê todas as linhas do arquivo
                if (f'Nome de usuário: {nome} |') in linha: # procurando pelo nome digitado
                    return True
    return False




def salvar_usuario(novo_nome, nova_senha):
    with open('data_base.txt', 'a', encoding='utf-8') as arquivo: #salva o usuário utilizando o modo 'a' para não apagar o que já tem no arquivo
        arquivo.write(f'Nome de usuário: {novo_nome} | Senha: {nova_senha}\n')



def login():
    global user_atual # usuário global para administrar as listas de favoritos depois
    print('--- LOGIN ---')
    nome = input('Digite seu nome de usuário: ')
    senha = input('Digite sua senha: ')
    correto = senha_check(nome, senha) # var criada para ajudar a retornar sim ou não
    while not correto: # enquanto for False, fica em loop de correção
        print('Nome e/ou senha incorretos.')
        nome = input('Digite seu nome de usuário: ')
        senha = input('Digite sua senha: ')
        correto = senha_check(nome, senha)
    else: # se for True, entra no sistema
        user_atual = nome # define o user logado como o user global
        reset()
        carregar_favoritos()
        print('BEM-VINDO À FEI TV!')
        print('Prepare-se para explorar tudo que nós temos à oferecer.')
        time.sleep(3)
        reset()
        nav_sistema()  #Puxa o menu de usuário


def senha_check(nome, senha):
    if os.path.exists('data_base.txt'):
        with open('data_base.txt', 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                partes = linha.strip().split('|') #transforma o que está no arquivo em uma lista com 2 indicies
                if len(partes) == 2: # garante que o que está armazenado foi dividido em 2 partes
                    nome_armazenado  = partes[0].strip() #strip remove \n e espaços vazios para uma leitura precisa
                    senha_armazenada = partes[1].strip()
                    if nome_armazenado == f'Nome de usuário: {nome}' and senha_armazenada == f'Senha: {str(senha)}': # verifica se o que foi digitado é exatamente igual ao que está no arquivo
                        return True #Acesso Liberado
    return False #Senha e/ou nome incorreto(s)




def carregar_favoritos(): #essa função serve para verificar se um user tem uma lista de favoritos salva ou se ainda vai criar uma. Ela é ativada em todo login de user
    global lista_favoritos #definido como global para que cada usuário logado tenha sua prórpria lista
    lista_favoritos = [] 

    if os.path.exists('favoritos.txt'):
        with open('favoritos.txt', 'r', encoding='utf-8') as arquivo:
            linhas = arquivo.readlines() #guarda as linhas do arquivo

        logado = False #var de verificação pra identificar o user logado na sessão
        for item in linhas:
            if item.strip() == f'[{user_atual}]':  #Encontra o user logado
                logado = True
            elif item.startswith('[') and logado:  #User que está no DB, porém não está logado
                break
            elif logado and item.strip():  #Identifica os titulos que o usuário tem
                lista_favoritos.append(item.strip()) #guarda eles


def salvar_favoritos(): 
    outras_linhas = []  #Guarda os logs de outros users para não perder os dados

    if os.path.exists('favoritos.txt'):
        with open('favoritos.txt', 'r', encoding='utf-8') as arquivo:
            linhas = arquivo.readlines()

        logado = False
        for item in linhas: #item = memória 
            if item.strip() == f'[{user_atual}]': 
                logado = True  #Sessão do user atual a função ignora pois esse user está logado e vai ter sua lista atualizada enquanto o programa roda
            elif item.startswith('[') and logado:
                logado = False  #Sessão de outro user, guarda na memória
                outras_linhas.append(item)  #Adiciona a linha do próximo user
            elif not logado:
                outras_linhas.append(item)  #Mantém os dados dos outros users

    with open('favoritos.txt', 'w', encoding='utf-8') as arquivo: # reescreve o arquivo para deixar a lista do user atual atualizada
        arquivo.writelines(outras_linhas) #escreve o log dos outros users
        arquivo.write(f'[{user_atual}]\n') #escreve a lista do user atual atualizada
        for titulo in lista_favoritos:
            arquivo.write(f'{titulo}\n')



#----------------------------------------------Navegação-----------------------------------------------

def nav_sistema(): #menu de navegação do usuário
    while True:
        print('--- MENU DO USUÁRIO ---')
        print(f'Olá, {user_atual}! Para onde quer ir?') # user atual para manter o usuário global
        print('1. Ver Catálogo')
        print('2. Gerenciar Lista de Favoritos')
        print('3. Sair')

        opcao = int(input(''))

        if opcao == 1:
            nav_catalogo()# entra no catálogo e mantém o menu do catálogo conectado com esse menu do usuário
        elif opcao == 2:
            nav_favs() # igual ao catalogo
            
        elif opcao == 3:
            reset()
            print('Saindo da plataforma. Até logo!')
            break
        else:
            print('Opção inválida. Digite novamente.')
            time.sleep(3)


def nav_catalogo():
    while True: # loop estabelecido para manter o usuário navegando por aqui
        reset()
        print('-------CATÁLOGO-------')
        print('1. Interestelar (2014)')
        print('2. Speed Racer (2008)')
        print('3. The Last of Us (2023)')
        print('4. F1: O Filme (2025)')
        print('5. Shameless (2011)')
        print('6. Invencível (2021)')
        print('7. The Boys (2019)')
        print('8. Devoradores de Estrelas (2026)')
        print('9. Dexter (2006)')
        print('10. Need for Speed (2014)')
        print('=======11. Voltar ao menu=======')

        opcao = int(input('\nDigite o número do título: '))

        if opcao == 11:
            reset()
            break  #break criado para retornar ao menu do usuário
        elif 1 <= opcao <= 10:
            nav_titulo(opcao) # acessa os titulos com base na escolha do usuário
        else:
            print('Opção inválida.')
            time.sleep(3)




def nav_titulo(opcao):
    titulo = catalogo[opcao] #var que afirma que o titulo será puxado do dicionário através escolha do user
    print(f"\nNOME: {titulo['nome']} | ANO: {titulo['ano']} | DURAÇÃO: {titulo['duracao']} | LIKES: {titulo['likes']}")
    print('\nO que deseja fazer?')
    print('1. ▶  Assistir')
    print('2. ♥  Dar like')
    print('3. ★  Adicionar aos Favoritos')
    print('4. Voltar ao Catálogo')

    acao = int(input(''))

    if acao == 1:
        print(f"\n▶ Reproduzindo {titulo['nome']}... Boa sessão, {user_atual}!")
        time.sleep(3)
    elif acao == 2:
        titulo['likes'] += 1
        print(f"♥ Você curtiu {titulo['nome']}! Total de likes: {titulo['likes']}") # a quantidade de likes se atualiza enquanto o usuário estiver logado
        time.sleep(3)
    elif acao == 3:
        print(f"★ '{titulo['nome']}' adicionado aos seus favoritos!")  # favoritos
        lista_favoritos.append(titulo['nome']) #adiciona a escolha do user na lista
        salvar_favoritos() #salva a informação da lista no arquivo txt com o nome do user
        time.sleep(2)
    elif acao == 4:
        print('Voltando ao cátalogo...')# conecta a navegação do catálogo com a dos titulos
    else:
        print('Opção inválida.')
        time.sleep(3)


def nav_favs():
    while True:
        reset()
        print('-----FAVORITOS-----')
        print('Bem vindo à sua lista de favoritos, ', user_atual, '!')
        print()
        print ('O que deseja fazer?')
        print('1. Acessar a lista')
        print('2. Assistir um título da lista.')
        print('3. Remover um título da lista')
        print('4. Voltar ao menu inicial.' )

        escolha = int(input(''))


        if escolha == 1:
            reset()
            if lista_favoritos == []:
                print('Você não adicionou nenhum título ainda!')
                time.sleep(3)
            else:
                print('--- SUA LISTA DE FAVORITOS ---')
                for i in range(len(lista_favoritos)): #gera os itens da lista em uma sequência
                    print(f'{i + 1}. {lista_favoritos[i]}') # deixa arrumadinho para o user digitar o numero do titulo e corresponder ao indice
                time.sleep(3)

        elif escolha == 2:
            reset()
            if lista_favoritos == []:
                print('Você não adicionou nenhum título ainda!')
                time.sleep(3)
            else:
                print('--- ASSISTIR DA LISTA ---')
                for i in range(len(lista_favoritos)):
                    print(f'{i + 1}. {lista_favoritos[i]}')
                print()
                opcao = int(input('Digite o número do título que deseja assistir: '))
                if 1 <= opcao <= len(lista_favoritos):
                    escolhido = lista_favoritos[opcao - 1] #
                    print(f'\n▶ Reproduzindo {escolhido}... Boa sessão, {user_atual}!')
                    time.sleep(3)
                else:
                    print('Opção inválida.')
                    time.sleep(3)

        elif escolha == 3:
            reset()
            if lista_favoritos == []:
                print('Você ainda não adcionou nenhum titulo!')
                time.sleep(3)
            else:
                print('--- REMOVER DA LISTA ---')
                for i in range(len(lista_favoritos)):
                    print(f'{i + 1}. {lista_favoritos[i]}')
                print()
                opcao = int(input('Digite o número do título que deseja remover: '))
                if 1 <= opcao <= len(lista_favoritos):
                    removido = lista_favoritos[opcao - 1]
                    lista_favoritos.remove(removido)
                    salvar_favoritos()
                    print(f'{removido} removido dos seus favoritos!')
                    time.sleep(3)
                else:
                    print('Opção inválida.')
                    time.sleep(3)

        elif escolha == 4:
            reset()
            break



# -----------------A LÓGICA------------------
# inicio com menu inicial
logo()
print('Seja Bem Vindo ao FEI TV!')
print('Escolha uma opção:')
print('1. Criar nova conta')
print('2. Fazer login')
print('3. Sair')

while True:
    opcao = int(input(''))
    if opcao == 1:
        reset()
        logo()
        nova_conta() #cadastra um novo user e depois direciona para o login
        break
    elif opcao == 2:
        reset()
        logo()
        login() #realizza o login e direciona para o menu do usuário
        break
    elif opcao == 3:
        logo()
        print('Saindo da plataforma. Até logo!')
        break
    else:
        print('Opção inválida. Digite novamente.')