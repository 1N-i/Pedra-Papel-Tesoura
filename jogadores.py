import random #Baixa o random

pessoas = {
"Escultor": ("pedra", "pedra"),
"Diplomata": ("papel", "papel"),
"Alfaiate": ("tesoura", "tesoura"),
"Arquiteto": ("pedra", "papel"),
"Artista": ("papel", "tesoura"),
"Ferreiro": ("tesoura", "pedra"),
"General": ("pedra", "papel", "tesoura"),
"Cientista": ("pedra", "papel", "tesoura")
}

def sorteio(dicionario):
    bot_nome, bot_estrategia = random.choice(list(dicionario.items()))
    robo_nome, robo_estrategia = random.choice(list(dicionario.items()))
    while bot_nome == robo_nome:
        robo_nome, robo_estrategia = random.choice(list(dicionario.items()))

    bot_estrat = bot_estrategia; robo_estrat = robo_estrategia
    dicionario.pop(bot_nome); dicionario.pop(robo_nome)

    esc_bot = random.choice(bot_estrategia) #Opção do bot
    esc_robo = random.choice(robo_estrategia) #Opção do robo
    while esc_bot == esc_robo:
        esc_bot = random.choice(bot_estrategia) #Opção do bot
        esc_robo = random.choice(robo_estrategia) #Opção do robo
    return bot_nome, esc_bot, bot_estrat, robo_nome, esc_robo, robo_estrat