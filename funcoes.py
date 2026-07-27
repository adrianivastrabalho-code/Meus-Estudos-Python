import classes as cl
import listas as lt
import random 
import time

def numval():
    print("Escolha por favor um numero válido.")


def pergunta_menu_principal(): # def do menu principal
    while True:
        try:
            pergunta_acoes = int(input("""O que você deseja fazer?
1) Explorar a floresta.
2) Visitar a Cripta dos Mortos.
3) Visualizar estatisticas
4) Visitar a Loja
"""))
        except ValueError:
            numval()
            continue

        if pergunta_acoes > 4 or pergunta_acoes < 1:
            numval()
            continue

        return pergunta_acoes
    

def explorando(): # funcao pra deixar a exploracao mais independente, se eu precisar usar em outro lugar eu tenho ela aq
        print(random.choice(lt.f_exploracao))
        time.sleep(1)
        buscando_monstro = random.randint(1, 10)
        buscando_tesouro = random.randint(1, 100)
        if buscando_tesouro > 95 and buscando_monstro <= 6:
            return 1
        elif buscando_monstro <= 6:
            print(random.choice(lt.f_nada_aconteceu))
            return 2
        elif buscando_monstro >= 7:
            return 3
        

def explorar_a_floresta(): # def pra realizar a exploracao na floresta, usei flase e true pois n vai precisar e nem depender de valor
    jogador = lt.jogadores[0]
    drc = random.choice(lt.direcoes)
    print(f"Você dispara, correndo na direção {drc}, rumo a floresta..")
    while True:
        explorando_floresta = explorando()
        if explorando_floresta == 1:
            print("Você encontrou 100 moedas de ouro!")
            jogador.adiciona_ouro(100)
            time.sleep(2)
            questiona_apos_combate()
            time.sleep(1)
            return 

        if explorando_floresta == 2:
            while True:
                try: 
                    reexploracao = int(input("""Deseja continuar explorando?
1) Sim
2) Não"""))

                except ValueError:
                    numval()
                    continue

                if reexploracao < 1 or reexploracao > 2:
                    numval()
                    continue

                elif reexploracao == 1:
                    break
                else:
                    time.sleep(2)
                    return False # aqui ele pergunta se quer continuar explorando, se nao quiser o sistema acaba
        elif explorando_floresta == 3:
            time.sleep(2)
            return True # aqui ele continua explorando


def escolhe_um_monstro():
    jogador = lt.jogadores[0]
    if jogador.hp_maximo < 150:
        dados_do_monstro = random.choice(lt.monstros)
    else:
        dados_do_monstro = random.choice(lt.monstros + lt.monstros_tier_2)

    monstro_encontrado = cl.Inimigos(*dados_do_monstro)

    time.sleep(1)
    return monstro_encontrado


def vence_combate(monstro_encontrado):
    ouro_do_combate = monstro_encontrado.dropou_ouro()
    xp_do_combate = monstro_encontrado.dropou_xp()
    lt.jogadores[0].adiciona_xp(xp_do_combate)
    lt.jogadores[0].adiciona_ouro(ouro_do_combate)
    print(f"Você ganhou {ouro_do_combate} moedas de ouro e {xp_do_combate} pontos de experiencias nesta batalha!")
    time.sleep(2)


def verifica_se_subiu_de_nivel():
    jogador = lt.jogadores[0]
    while True:
        if jogador.xp >= 100:
            jogador.xp -= 100
            jogador.subiu_de_nivel()
            time.sleep(2)
        elif jogador.xp <= 100:
            break


def informações_do_monstro(monstro_encontrado):
    print(f"Nome : {monstro_encontrado.nome} | Pontos de vida : {monstro_encontrado.hp}")
    time.sleep(2)


def combate(): 
    monstro_encontrado = escolhe_um_monstro()
    print(random.choice(lt.f_exploracao_bem_sucedida), f"Era um {monstro_encontrado.nome}!!!") # aqui ele printa uma frase aleatoria de exploracao
    jogador = lt.jogadores[0]

    while True:

        if jogador.hp <= 0:
            jogador.ouro //= 2
            jogador.hp = jogador.hp_maximo
            print("Você desmaiou...")
            time.sleep(3)
            print("Você não lembra de nada... Você foi roubado por bandidos.. Moradores da vila te resgataram e te levaram à vila..")
            time.sleep(2)
            return

        informações_do_monstro(monstro_encontrado) # mostra o nome e a vida do monstro
        time.sleep(2)
        turno = menu_de_combate() # puxa as opções de turno p ataque etc
        time.sleep(1)

        resultados = acoes_de_combate(turno, monstro_encontrado) # executa a opção escolhida no menu, com exceção do index
        time.sleep(2)

        if resultados == 1:
            continue

        if resultados == "Correu":
            print("Você correu com sucesso!")
            return
        elif resultados == "Nao correu":
            print("Não foi possivel correr..")

        if monstro_encontrado.hp == 0:

            print("Você derrotou o monstro!")
            time.sleep(1)
            vence_combate(monstro_encontrado)
            verifica_se_subiu_de_nivel()
            questiona_apos_combate()
            time.sleep(1)
            return

        if monstro_encontrado.nome == "Bandido" and monstro_encontrado.hp > 0:
            print("O bandido fugiu... Você o persegue até a vila mas ele se perde no meio da multidão...")
            time.sleep(2)
            return
        
        print("Você finalizou seu turno! O monstro se prepara para atacar!")
        time.sleep(2)

        ataque_do_monstro(monstro_encontrado)
        time.sleep(2)


def menu_de_combate():
    while True:
        try:
            turno = int(input("""O que você deseja fazer?
1) Atacar
2) Correr
3) Ler Index do Monstro """))

        except ValueError:
            numval()
            continue

        if turno < 1 or turno > 3:
            numval()
            continue

        time.sleep(1)
        return turno
    

def acoes_de_combate(turno, monstro_encontrado):
    while True:
        if turno == 1:
            print(random.choice(lt.frases_pre_ataque))
            pontos_de_dano = lt.jogadores[0].ataca_monstro()
            hp_do_monstro = monstro_encontrado.foi_atacado(pontos_de_dano) # notando que eu preciso alterar a posição da lista de acordo com o jogador que eu usar, futuramente
            print(f"Você desfere {pontos_de_dano} pontos de dano!! O {monstro_encontrado.nome} agora está com {hp_do_monstro} pontos de vida!")
            time.sleep(1)
            return

        if turno == 2:
            chance_de_correr = random.randint(1, 100)
            if chance_de_correr < 40:
                time.sleep(1)
                return "Correu"
            else:
                time.sleep(1)
                return "Nao correu"

        if turno == 3:
            print(monstro_encontrado)
            time.sleep(5)

            if monstro_encontrado.nome == "Bandido":
                time.sleep(1)
                return
            else:
                time.sleep(1)
                return 1


def ataque_do_monstro(monstro_encontrado):
    jogador = lt.jogadores[0]
    print(f"Seu nome : {jogador.nome} | Seu HP : {jogador.hp}")
    time.sleep(1)
    dano_causado_pelo_monstro = monstro_encontrado.monstro_atacou()
    hp_do_jogador = jogador.foi_atacado(dano_causado_pelo_monstro)
    print(f"O monstro {monstro_encontrado.nome} desferiu {dano_causado_pelo_monstro} pontos de ataque. Você agora está com {hp_do_jogador} pontos de vida.")
    time.sleep(1)
    return dano_causado_pelo_monstro


def questiona_apos_combate():
    while True:
        jogador = lt.jogadores[0]
        print(f"{jogador.nome} | Seu HP : {jogador.hp} | Seu ouro : {jogador.ouro}")
        try:
            questiona_combate = int(input("""O que você deseja fazer? 
    1) Voltar a vila
    2) Descansar e recuperar o HP
    3) Continuar explorando"""))

        except ValueError:
            numval()
            continue

        if questiona_combate < 1 or questiona_combate > 3:
            numval()
            continue

        if questiona_combate == 1:
            time.sleep(2)
            return
        elif questiona_combate == 2:
            descanso_de_hp()
        elif questiona_combate == 3:
            time.sleep(2)
            achou_monstro = explorar_a_floresta()
            if achou_monstro:
                time.sleep(2)
                combate()
        return


def descanso_de_hp():
    jogador = lt.jogadores[0]
    print("Descansando...")
    time.sleep(3)
    print("Você descansou! HP Cheio!")
    jogador.hp = jogador.hp_maximo


def historia_do_jogo():
    print("Olá jogador! Tudo certo! Bem vindo à Mabolandia, um local de paz e harmonia!")
    time.sleep(2)
    print("A Mabolandia aceita todas as pessoas, porém aqui você precisará batalhar para conquistar as suas coisas!")
    time.sleep(2)
    print("Por isso, sinta-se a vontade para explorar todos os ambientes que puder! Há uma cripta na Mabolandia, mas ninguem sabe o que tem la...")
    time.sleep(2)
    print("Dentro da loja você poderá comprar itens que vão te deixar mais forte!")
    time.sleep(2)
    print("Aproveite a estadia!")
    time.sleep(2)


def lobby():
    print("Você está na vila!")
    time.sleep(2)

def chama_menu_loja():

    jogador = lt.jogadores[0]

    while True:
        try:
            menu_loja = int(input(f"""
Cada compra equivale a + 5 do atributo selecionado!
                
Sua bolsa de moedas | {jogador.ouro} | Sua bolsa de moedas
            
O que você deseja comprar?

1) Mais HP! ---- $ 50 
2) Mais Dano ---- $ 60 

"""))
        except ValueError:
            numval()
            continue
        if menu_loja > 2 or menu_loja < 1:
            numval()
            continue

        elif menu_loja == 1 and jogador.ouro >= 50:
            jogador.remove_ouro(50)
            jogador.adiciona_hp()
            print(f"Você usou 50 ouros e ganhou 5 de hp! Seu ouro agora é de {jogador.ouro} e seu hp agora é de {jogador.hp}.")
            time.sleep(2)

        elif menu_loja == 2 and jogador.ouro >= 60:
            jogador.remove_ouro(60)
            jogador.adiciona_dano()
            print(f"Você usou 60 ouros e ganhou 5 de dano! Seu ouro agora é de {jogador.ouro} e seu dano agora é de {jogador.dano[0]} até {jogador.dano[1]}.")
            time.sleep(2)

        else:
            print("Você não tem dinheiro suficiente!")
            time.sleep(1)

        while True:
            try:
                comprar_novamente = int(input("""Deseja comprar novamente?
1) Sim
2) Não"""))
            except ValueError:
                numval()
                time.sleep(2)
                continue

            if comprar_novamente < 1 or comprar_novamente > 2:
                numval()
                time.sleep(2)
                continue

            elif comprar_novamente == 1:
                time.sleep(2)
                break

            else:
                time.sleep(2)
                return


def historia_da_cripta():
    print("""Olá! Aventureiro! Se você está aqui é porque está em busca de novos desafios, porém, o que você verá nesta Cripta será diferente de tudo que você ja vivenciou!
Está Cripta é o calabouço das maiores feras que ja passaram pela Mabolandia, e durante seculos as pessoas vivem com medo do retorno destas criaturas!
A Cripta é dividida em 3 salas, compostas por monstros diferentes! Ninguem nunca voltou para contar historia.. Salve a Mabolandia e derrote os monstros!
""")


def cripta_dos_mortos():

    jogador = lt.jogadores[0]
    cripta = lt.criptas[0]

    if cripta.numero == 1:
        monstro_da_cripta = cl.Inimigos(*lt.super_monstros[0])
        historia_da_cripta()
        time.sleep(5)
        print("Você entra na Cripta.. As paredes ecoam.. Tudo aqui é diferente da floresta..")
        print(f"Você olha, uma criatura enorme esta em sua frente... É um {monstro_da_cripta.nome}!")

        while True:
            if jogador.hp <= 0:
                jogador.ouro //= 2
                jogador.hp = jogador.hp_maximo
                print("Você desmaiou...")
                time.sleep(3)
                print("""Você não lembra de nada... Você foi roubado por bandidos.. Moradores da vila te resgataram e te levaram à vila..
Talvez se você treinasse mais...""")
                return

            informações_do_monstro(monstro_da_cripta)
            turno = menu_de_combate() 
            if turno == 2:
                print("Não é possivel correr da cripta dos mortos!")
                continue

            resultado = acoes_de_combate(turno, monstro_da_cripta)
            if resultado == 1:
                continue

            if monstro_da_cripta.hp <= 0:
                vence_combate(monstro_da_cripta)
                verifica_se_subiu_de_nivel()
                cripta.adiciona_sala()
                print("""Parabens! Você completou a primeira sala da cripta dos mortos! Os proximos desafios serão ainda piores....
    - Você vê um pequeno esqueleto correndo pra dentro da Cripta.. Ele espalhará para a cripta sobre você...""")
                return

            ataque_do_monstro(monstro_da_cripta)

    if cripta.numero == 2:
        print("Você avança na Cripta, passa pela primeira sala, ainda há ossos de sua primeira batalha!")
        time.sleep(2)
        monstro_da_cripta = cl.Inimigos(*lt.super_monstros[1])
        print("Você chega a segunda sala da Cripta.. E novamente você sente que algo está errado... Agora o chão cheira a carne podre...")
        print(f"Você olha, uma criatura enorme esta em sua frente... É um {monstro_da_cripta.nome}!")

        while True:
            if jogador.hp <= 0:
                jogador.ouro //= 2
                jogador.hp = jogador.hp_maximo
                print("Você desmaiou...")
                time.sleep(3)
                print("""Você não lembra de nada... Você foi roubado por bandidos.. Moradores da vila te resgataram e te levaram à vila..
Talvez se você treinasse mais...""")
                return

            informações_do_monstro(monstro_da_cripta)
            turno = menu_de_combate() 
            if turno == 2:
                print("Não é possivel correr da cripta dos mortos!")
                continue

            resultado = acoes_de_combate(turno, monstro_da_cripta)
            if resultado == 1:
                continue

            if monstro_da_cripta.hp <= 0:
                vence_combate(monstro_da_cripta)  
                verifica_se_subiu_de_nivel()              
                cripta.adiciona_sala()
                print("""Parabens! Você completou a segunda sala da cripta dos mortos...
    - Você vê um pequeno esqueleto zumbi pra dentro da cripta.. Você sabe que sua cabeça vale muito para os monstros da cripta...""")
                return

            ataque_do_monstro(monstro_da_cripta)


    if cripta.numero >= 3:
        print("Você avança na Cripta, passa pela primeira sala, ainda há ossos de sua primeira batalha!")
        time.sleep(2)
        print("Agora a segunda sala, a cabeça do zumbi ainda está ali! Mesmo sendo carne podre, aquilo nunca se decompõe..")
        time.sleep(2)
        monstro_da_cripta = cl.Inimigos(*lt.super_monstros[2])
        print("Você chega a terceira sala... Aqui é quente demais, você sua feito um porco...")
        print(f"Você olha para frente, há uma criatura colossal ali... É um {monstro_da_cripta.nome}!!!!!!!!!!")

        while True:
            if jogador.hp <= 0:
                jogador.ouro //= 2
                jogador.hp = jogador.hp_maximo
                print("Você desmaiou...")
                time.sleep(3)
                print("""Você não lembra de nada... Você foi roubado por bandidos.. Moradores da vila te resgataram e te levaram à vila..
Talvez se você treinasse mais...""")
                return

            informações_do_monstro(monstro_da_cripta)
            turno = menu_de_combate() 
            if turno == 2:
                print("Não é possivel correr da cripta dos mortos!")
                continue

            resultado = acoes_de_combate(turno, monstro_da_cripta)
            if resultado == 1:
                continue

            if monstro_da_cripta.hp <= 0:
                vence_combate(monstro_da_cripta)
                verifica_se_subiu_de_nivel()
                cripta.adiciona_sala()
                print("""Parabens! Você completou a cripta dos mortos!!! Você pega a cabeça deste dragão e volta para a vila para mostrar sua conquista!""")
                time.sleep(2)
                print("Os moradores da vila te enxergam como um heroi! Uma estatua foi feita em seu homenagem no centro da cidade!")
                time.sleep(2)
                print("Você é o ser mais forte desta vila! Nada pode te parar! Parabens pela sua jornada guerreiro! Você ainda poderá enfrentar o dragão de novo se você quiser.")
                time.sleep(2)
                return

            ataque_do_monstro(monstro_da_cripta)