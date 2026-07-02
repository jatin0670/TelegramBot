import telebot
import os
  
BOT_TOKEN = os.environ["BOT_TOKEN"]

print(f"DEBUG: token length = {len(BOT_TOKEN)}, value = {repr(BOT_TOKEN)}")


bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(['start'])
def start(message):
    bot.reply_to(message, """Welcome to the TestBot
    /help -> For more Functions""")


@bot.message_handler(['help'])
def help(message):
    bot.reply_to(message, """/start -> Start the Bot
    /bbs -> Latest BBS YT video
    /dankrishu -> bhau's video
    /ff -> Family Friendly video
    /crispycon -> Crispy Concords vide
    /pikau -> pikauLive video
    /barelycamp ->barely camping video
    /coryxkenshin -> cory's video""")
    
@bot.message_handler(['bbs'])
def bbs(message):
    bot.reply_to(message, "https://youtu.be/imrsaCM3zzs?si=z_vRHUrKVFoB9te1")


@bot.message_handler(['ff'])
def ff(message):
    bot.reply_to(message, "https://youtu.be/jkiC66QV6vo?si=fHFGT6v25R_Lt8h_") 


@bot.message_handler(['crispycon'])   
def crispycon(message):
    bot.reply_to(message, "https://youtu.be/O1KQ9fXVgF0?si=e2vDmub4P5IZnygF")


@bot.message_handler(['pikau'])
def pikau(message):
    bot.reply_to(message,"https://youtu.be/Z4YqolCjkAE?si=e_TH2k9s3Sb4Yzgg")   


@bot.message_handler(['barelycamp'])
def barelycamp(message):
    bot.reply_to(message, "https://youtu.be/JYJ1nMKOJoo?si=iFx2NnmYrCzoqHFD")   


@bot.message_handler(['coryxkenshin'])
def coryxkenshin(message):
    bot.reply_to(message, "https://youtu.be/1KNdhhmxB-4?si=gjpEAdHaRn2WyNX3")  


@bot.message_handler(['dankrishu'])
def dankrishu(message):
    bot.reply_to(message, "https://youtu.be/pJe8sfrCkp4?si=m6zg-OWM58Yo8J4c")  


@bot.message_handler()
def cusotm(message):
    bot.reply_to(message, "Sorry! i cant understand this")


bot.polling()