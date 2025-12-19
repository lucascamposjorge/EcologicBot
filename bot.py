import discord
from settings import settings

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_message(message):
    if message.content.startswith('$DiaADia'):
        await message.channel.send("Reduzir o uso de plástico (sacolas, canudos, copos descartáveis.)\n"
                                   "Separar o lixo para reciclagem (papel, plástico, vidro e metal).\n"
                                   "Reutilizar materiais sempre que possível.\n"
                                   "Evitar desperdício de água (banhos mais curtos, fechar a torneira).\n"
                                   "Economizar energia elétrica (apagar luzes, usar lâmpadas).")
    elif message.content.startswith('$Transporte'):
        await message.channel.send("Usar transporte público em vez de carro.\n"
                                   "Caminhar ou usar bicicleta para trajetos curtos.\n"
                                   "Compartilhar caronas.\n"
                                   "Optar por veículos elétricos ou híbridos, quando possível.")
    elif message.content.startswith('$MeioAmbiente'):
        await message.channel.send("Plantar árvores e cuidar de áreas verdes.\n"
                                   "Evitar queimadas e denunciar práticas ilegais.\n"
                                   "Participar de mutirões de limpeza em praias, rios e bairros.\n"
                                   "Proteger rios e nascentes, evitando jogar lixo ou esgoto.")

client.run(settings['TOKEN'])
