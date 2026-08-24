import os
import asyncio
import discord

from discord.ext import commands
from dotenv import load_dotenv

from views.raid_view import RaidView
from storage.database import load_raids


load_dotenv()

TOKEN = os.getenv("TOKEN")


intents = discord.Intents.default()
intents.message_content = True
intents.members = True


bot = commands.Bot(
    command_prefix="!",
    intents=intents
)



@bot.event
async def on_ready():

    print(f"{bot.user} 로그인 완료!")


    # 저장된 레이드 View 복구
    raids = load_raids()

    for message_id, raid_data in raids.items():

        try:
            bot.add_view(
                RaidView(raid_data),
                message_id=int(message_id)
            )

        except Exception as e:
            print(
                f"View 복구 실패 {message_id}: {e}"
            )


    try:

        synced = await bot.tree.sync()

        print(
            f"슬래시 명령어 {len(synced)}개 동기화 완료"
        )

    except Exception as e:
        print(e)



async def load():

    await bot.load_extension(
        "commands.raid"
    )



asyncio.run(load())


bot.run(TOKEN)