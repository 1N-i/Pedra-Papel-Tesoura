from partida import Rps
from jogadores import sorteio, pessoas
jogo = Rps()

for i in range(4):
    bot_nome, esc_bot, bot_estrat, robo_nome, esc_robo, robo_estrat = sorteio(pessoas)
    jogo.jogar(bot_nome, esc_bot, bot_estrat, robo_nome, esc_robo, robo_estrat)
print(list(jogo.dicionario.keys()))

semis = jogo.dicionario.copy(); jogo.dicionario.clear()
for i in range(2):
    bot_nome, esc_bot, bot_estrat, robo_nome, esc_robo, robo_estrat = sorteio(semis)
    jogo.jogar(bot_nome, esc_bot, bot_estrat, robo_nome, esc_robo, robo_estrat)
print(list(jogo.dicionario.keys()))

final = jogo.dicionario.copy(); jogo.dicionario.clear()
bot_nome, esc_bot, bot_estrat, robo_nome, esc_robo, robo_estrat = sorteio(final)
jogo.jogar(bot_nome, esc_bot, bot_estrat, robo_nome, esc_robo, robo_estrat)
print(f"Vencedor final: {list(jogo.dicionario.keys())}")