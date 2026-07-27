import random

class Jogadores:

    def __init__(self, nome, classe):

        self.nome = nome
        self.classe = classe
        self.hp = 100
        self.hp_maximo = 100
        self.dano = (15, 40)
        self.ouro = 0
        self.nivel = 0
        self.xp = 0

    def __str__(self):
        return f"""Informações de Jogador: 
        Nome: {self.nome}
        Classe: {self.classe}
        Health Points: {self.hp}
        Poder: Entre {self.dano[0]} e {self.dano[1]}
        Ouro: {self.ouro}
        Nivel: Nivel {self.nivel}, {self.xp} de 100 pontos de experiencia."""
    

    def ataca_monstro(self): # def pro usuario atacar
        pontos_de_dano = random.randint(*self.dano)
        return pontos_de_dano


    def foi_atacado(self, valor):
        self.hp -= valor
        if self.hp < 0:
            self.hp = 0

        return self.hp
    

    def adiciona_ouro(self, drop_ouro): # def pra adicionar o ouro do dropou_ouro no inventario do jogador
        self.ouro += drop_ouro
        return self.ouro
    

    def remove_ouro(self, quantidade):
        self.ouro -= quantidade


    def adiciona_dano(self):
        self.dano = (self.dano[0] + 5, self.dano[1] + 5)


    def adiciona_xp(self, drop_xp): # def pra adicionar o xp no final da batalhar
        self.xp += drop_xp
        return self.xp

    def adiciona_hp(self):
        self.hp += 5
        self.hp_maximo += 5
    

    def subiu_de_nivel(self):
        self.nivel += 1
        self.hp += 10
        self.hp_maximo += 10


        self.dano = (self.dano[0] + 5, self.dano[1] + 5)
        print(f"Você subiu para o nivel {self.nivel}!! Seu ataque e seu HP aumentaram! Seu hp agora é de {self.hp} e seu ataque está entre {self.dano[0]} e {self.dano[1]}!")


class Inimigos:

    def __init__(self, nome, hp, dano, drop_de_ouro, drop_de_xp, descricao):

        self.nome = nome
        self.hp = hp
        self.dano = dano
        self.drop_de_ouro = drop_de_ouro
        self.drop_de_xp = drop_de_xp
        self.descricao = descricao

    def __str__(self):
        return f"""Monstro | {self.nome}
Health Points | {self.hp}
Força | Entre {self.dano[0]} e {self.dano[1]}
Drop de Ouro | Entre {self.drop_de_ouro[0]} e {self.drop_de_ouro[1]}
Drop de XP | Entre {self.drop_de_xp[0]} e {self.drop_de_xp[1]}

Descrição do monstro:
  {self.descricao}
"""

    def monstro_atacou(self): # def pro monstro atacar
        return random.randint(*self.dano) #usando o * pois ele desempacota a tupla, sem preicsar usar [0] e [1]
    
    def foi_atacado(self, ataque): # def pra atacar o monstro
        self.hp -= ataque
        if self.hp <= 0:
            self.hp = 0
            return self.hp
        
        return self.hp
    
    def dropou_ouro(self): # def pra calcular o ouro dropado ao finalizar a batalha
        drop_ouro = random.randint(*self.drop_de_ouro) 
        return drop_ouro

    def dropou_xp(self): # def pra calcular o drop de xp no final da batalha
        drop_xp = random.randint(*self.drop_de_xp)
        return drop_xp

class Cripta_dos_Mortos:

    def __init__(self, salas):

        self.salas = salas
        self.numero = 1

    def adiciona_sala(self):
        self.numero += 1
