import funcoes as fc
import classes as cl
import listas as lt
import time

fc.historia_do_jogo()
while True:
    fc.lobby()

    while True:

        pergunta_acoes = fc.pergunta_menu_principal()
        if pergunta_acoes == 1:
            exploracao = fc.explorar_a_floresta()
            if not exploracao:
                break
            elif exploracao:
                fc.combate()


        elif pergunta_acoes == 2:
            fc.cripta_dos_mortos()

        elif pergunta_acoes == 3:
            print(lt.jogadores[0])
            time.sleep(5)


        elif pergunta_acoes == 4:
            fc.chama_menu_loja()

