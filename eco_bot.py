import discord


intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Hemos iniciado sesión como {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith("$hola"):
        await message.channel.send("Hola, como estas, espero que muy bien.  Si quieres saber cuanto tardan los objetos en descomponerse y cuanto daño le hacen a la tierra. Tambien te puedo decir que plantas son de ayuda al medio ambiente, solo preguntame.")
    elif message.content.startswith("$botelladevidrio"):
        await message.channel.send("La botella de vidrio tarda mas de 4 mil  años en descomponerse y aunque no libera sustancias toxicas, le puede causar daño a humanos y/o animales.")
    elif message.content.startswith("$latadeatun"):
        await message.channel.send("La lata de atun o de aluminio tarda 450 años (APROX) en descomponerse y este se fragmenta en microplasticos que contaminan el oceano, el suelo y mata a los animales.")
    elif message.content.startswith('$residuosdefruta'):
        await message.channel.send("Estos tardan en descomponerse de 2 semanas a 2 meses (APROX) y no le hace daño a la tierra, al contrario esta le sirve de abono a las plantas.")
    elif message.content.startswith("$plantas"):
        await message.channel.send("El aloe vera ayuda a purificar el aire" \
        "la lavanda perfuma el ambiente de forma natural" \
        "El poto sirve para aromatizar y perfumar el ambiente de interiores")
    elif message.content.startswith('$gracias'):
        await message.channel.send("\U0001f642")
    else:
        await message.channel.send(message.content)
    
client.run("MTUxNDcyMDU0MTk4OTE0MjUyOA.GHYfXO.1ySulR_eWWxl4fPAVTAWt4lugB4RrwG-eqX3YY")
