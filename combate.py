class Combate:

    def lutar(self, jogador, inimigo):

        while jogador.vida > 0 and inimigo.vida > 0:

            dano = jogador.atacar()
            inimigo.vida -= dano

            print(f"{jogador.nome} causou {dano} de dano.")

            if inimigo.vida <= 0:
                print(f"{inimigo.nome} foi derrotado!")
                break

            dano = inimigo.atacar()
            jogador.receber_dano(dano)

            print(f"Vida do jogador: {jogador.vida}")
            print(f"Vida do inimigo: {inimigo.vida}")