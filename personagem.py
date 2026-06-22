class Jogador:
    def __init__(self, nome):
        self.nome = nome
        self.vida = 100
        self.ataque = 15
        self.defesa = 8
        self.nivel = 1
        self.xp = 0

    def atacar(self):
        return self.ataque

    def receber_dano(self, dano):
        dano_real = max(0, dano - self.defesa)
        self.vida -= dano_real
        print(f"{self.nome} recebeu {dano_real} de dano.")

class Inimigo:
    def __init__(self, nome, vida, ataque):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque

    def atacar(self):
        return self.ataque