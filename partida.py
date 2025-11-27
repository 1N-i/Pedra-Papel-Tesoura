from time import sleep

class Rps:
    def __init__(self):
        self.dicionario = {}

    def jogar(self, bot_nome, esc_bot, bot_estrat, robo_nome, esc_robo, robo_estrat):
        sleep(6.5)
        if esc_bot == "pedra" and esc_robo == "tesoura" or \
                esc_bot == "papel" and esc_robo == "pedra" or \
                esc_bot == "tesoura" and esc_robo == "papel": #Vitória do bot
            self.dicionario[bot_nome] = bot_estrat
            print(f"\n{bot_nome} X {robo_nome} \n{esc_bot} X {esc_robo} \nVitória de {bot_nome} \n")

        else:
            self.dicionario[robo_nome] = robo_estrat #Vitória do robo
            print(f"\n{bot_nome} X {robo_nome} \n{esc_bot} X {esc_robo} \nVitória de {robo_nome} \n")