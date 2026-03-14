from random import randint
#Classe PAI ou SuperClasse ou Classe Base
class Personagem:
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida

    # #Getter (Permite a leitura do atributo VIDA)

    @property
    def vida(self):
        return self.__vida
    
    # #Setter (Aplica regras ao modifica a VIDA)

    @vida.setter
    def vida(self,valor):
        if valor <0:
            self.__vida = 0
        elif valor > 100:
            self.__vida = 100
            print(f"{self.nome} não pode receber valores maiores do que 100 pontos de vida")
            print(f"Portanto, {self.nome} recebeu {self.__vida} pontos de vida!")
        else:
            self.__vida = valor

    def atacar(self):
        print(f"{self.nome} realizou um ataque!")
    

#Classe que herda de Person:agem
class Guerreiro(Personagem):
    def __init__(self, nome, vida, forca):
        super().__init__(nome, vida)
        self.forca = forca
    
    @property
    def forca(self):
        return self.__forca

    @forca.setter
    def forca(self,valor):
        if valor <=0:
            self.__forca = randint (0,30)
            print(f"{self.nome} não pode receber valores de força menores ou igual a zero, portanto, receberá o valor {self.__forca}")
        elif valor >30:
            self.__forca = 30
            print(f"{self.nome} não pode receber valores de força maiores que 30, portanto, receberá o valor {self.__forca}")
        else:
            self.__forca = valor

    def atacar(self):
        ataque = self.forca - randint(0, 30)
        ataque = max(0, ataque)
        print(f"{self.nome} Golpeou com a espada causando {ataque} de dano!")
        return ataque

#Classe que também herda de Personagem
class Mago(Personagem):
    def __init__(self, nome, vida, magia):
        super().__init__(nome, vida)
        self.magia = magia
    
    @property
    def magia(self):
        return self.__magia
    
    @magia.setter
    def magia(self,valor):
        if valor <= 0:
            self.__magia = randint (0,30)
            print(f"{self.nome} não pode receber valores de magia menores ou igual a zero, portanto, receberá o valor {self.__magia}")
        elif valor > 30:
            self.__magia = 30
            print(f"{self.nome} não pode receber valores de magia maiores do que 30, portanto, receberá o valor de {self.__magia}")
        else:
            self.__magia = valor
    def atacar(self):
        ataque = self.magia - randint(0, 30)
        ataque = max(0, ataque) 
        print(f"{self.nome} Lançou uma magia causando {ataque} de dano!")
        return ataque


# #Polimorfismo em ação:

print("=-=-=-=-= Bem vindo a Batalha no Terminal =-=-=-=-=")
print("=-=-=-=-= Crie seus 2 Personagens =-=-=-=-=")
print("=-=-=-=-= Mago ou Guerreiro =-=-=-=-=")
print("=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=-=")

personagens = []
for q in range(0, 2):
    classePersonagem = int(input("Digite [1] - Guerreiro\nDigite [2] - Mago\nR: "))

    nome = input("Digite o nome do Seu Personagem: ")
    vida = int(input(f'{nome} possuirá Vida: '))

    if classePersonagem == 1:
        forca = int(input(f"{nome} possuirá Força: "))
        jogador = Guerreiro(nome, vida, forca)
    elif classePersonagem == 2:
        magia = int(input(f'{nome} possuirá Inteligencia: '))
        jogador = Mago(nome, vida, magia)
    
    personagens.append(jogador)
    print('============================')


jogador1 = personagens[0]
jogador2 = personagens[1]

print("==== Inicio da BATALHA ====")
print(f"==== {jogador1.nome} vs {jogador2.nome} ====")
print(f"==========================")

#Loop da Batalha

while True:
    #Turno 1
    if input(f"{jogador1.nome} deseja atacar? [S/N]: ") in "Ss":
        ataque = jogador1.atacar() #Polimorfismo
        jogador2.vida -= ataque
        print(f"{jogador2.nome} Agora tem {jogador2.vida} de vida!")
        print('====================')
        if jogador2.vida <= 0:
            print(f"{jogador2.nome} esta morto!, Parabens {jogador1.nome} voce venceu a Batalha!")
            break
    else:
        print(f"{jogador1.nome} passou a Vez!")
    
    #Turno 2
    if input(f"{jogador2.nome} deseja atacar? [S/N]: ") in "Ss":
        ataque = jogador2.atacar() #Polimorfismo
        jogador1.vida -= ataque
        print(f"{jogador1.nome} Agora tem {jogador1.vida} de vida!")
        print('====================')
        if jogador1.vida <= 0:
            print(f"{jogador1.nome} esta morto!, Parabens {jogador2.nome} voce venceu a Batalha!")
            break
    else:
        print(f"{jogador2.nome} passou a Vez!")

print('-------------')
print('FIM DE JOGO')
print('-------------')
