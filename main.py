from personagem import Jogador
from personagem import Inimigo
from combate import Combate

heroi = Jogador("Ismael")
goblin = Inimigo("Goblin", 60, 10)

combate = Combate()
combate.lutar(heroi, goblin)