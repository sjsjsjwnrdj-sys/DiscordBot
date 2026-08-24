import discord
from discord import app_commands
from discord.ext import commands

from views.raid_modal import RaidModal


class Raid(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(
        name="레이드생성",
        description="레이드 모집글을 생성합니다."
    )
    async def raid_create(
        self,
        interaction: discord.Interaction,
    ):
        await interaction.response.send_modal(
            RaidModal()
        )


async def setup(bot):
    await bot.add_cog(Raid(bot))