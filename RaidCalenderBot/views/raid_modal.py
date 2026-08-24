import discord

from views.raid_view import RaidView
from storage.database import load_data, save_data


class RaidModal(discord.ui.Modal, title="레이드 생성"):

    title_input = discord.ui.TextInput(
        label="레이드 제목",
        placeholder="예) 카멘 하드 1~4관",
        required=True,
        max_length=100
    )

    date_input = discord.ui.TextInput(
        label="날짜",
        placeholder="2026-07-20",
        required=True,
        max_length=20
    )

    time_input = discord.ui.TextInput(
        label="시간",
        placeholder="20:00",
        required=True,
        max_length=10
    )

    desc_input = discord.ui.TextInput(
        label="설명",
        style=discord.TextStyle.paragraph,
        required=False,
        max_length=500
    )

    async def on_submit(
        self,
        interaction: discord.Interaction
    ):

        raid_data = {
            "title": self.title_input.value,
            "date": self.date_input.value,
            "time": self.time_input.value,
            "description": self.desc_input.value or "-",

            # 모집자 정보
            "host_id": interaction.user.id,
            "host_name": interaction.user.display_name,

            "participants": []
        }

        embed = discord.Embed(
            title=f"📅 {raid_data['title']}",
            color=0x4CAF50
        )

        embed.add_field(
            name="👤 모집자",
            value=raid_data["host_name"],
            inline=False
        )

        embed.add_field(
            name="📅 날짜",
            value=raid_data["date"],
            inline=True
        )

        embed.add_field(
            name="🕒 시간",
            value=raid_data["time"],
            inline=True
        )

        embed.add_field(
            name="📝 설명",
            value=raid_data["description"],
            inline=False
        )

        embed.add_field(
            name="👥 참가자 (0명)",
            value="아직 참가자가 없습니다.",
            inline=False
        )

        view = RaidView(raid_data)

        await interaction.response.send_message(
            "레이드 모집글 생성 완료!",
            ephemeral=True
        )

        message = await interaction.channel.send(
            embed=embed,
            view=view
        )

        data = load_data()

        data[str(message.id)] = raid_data

        save_data(data)