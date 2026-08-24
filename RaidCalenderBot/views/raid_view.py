import discord

from storage.database import update_raid


class RaidView(discord.ui.View):

    def __init__(self, raid_data, timeout=None):
        super().__init__(timeout=timeout)

        self.raid_data = raid_data


    async def refresh_embed(
        self,
        interaction: discord.Interaction
    ):

        embed = interaction.message.embeds[0]

        participants = self.raid_data.get(
            "participants",
            []
        )

        if participants:
            text = "\n".join(
                [
                    f"ㆍ{p['name']}"
                    for p in participants
                ]
            )
        else:
            text = "아직 참가자가 없습니다."

        for index, field in enumerate(embed.fields):

            if field.name.startswith("👥 참가자"):

                embed.set_field_at(
                    index,
                    name=f"👥 참가자 ({len(participants)}명)",
                    value=text,
                    inline=False
                )

                break

        await interaction.message.edit(
            embed=embed,
            view=self
        )


    @discord.ui.button(
        label="참여",
        style=discord.ButtonStyle.green,
        custom_id="raid_join"
    )
    async def join(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        user = interaction.user

        participants = self.raid_data.setdefault(
            "participants",
            []
        )

        if any(
            p["id"] == user.id
            for p in participants
        ):
            await interaction.response.defer()
            return

        participants.append(
            {
                "id": user.id,
                "name": user.display_name
            }
        )

        update_raid(
            interaction.message.id,
            self.raid_data
        )

        await interaction.response.defer()

        await self.refresh_embed(
            interaction
        )

        # 모집자 알림 (5초 후 자동 삭제)
        host = interaction.guild.get_member(
            self.raid_data["host_id"]
        )

        if host:

            await interaction.channel.send(
                f"{host.mention}\n"
                f"🔔 **{user.display_name}**님이 "
                f"**{self.raid_data['title']}** 레이드에 참여했습니다.",
                delete_after=5
            )


    @discord.ui.button(
        label="취소",
        style=discord.ButtonStyle.red,
        custom_id="raid_leave"
    )
    async def leave(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        user = interaction.user

        participants = self.raid_data.get(
            "participants",
            []
        )

        self.raid_data["participants"] = [
            p
            for p in participants
            if p["id"] != user.id
        ]

        update_raid(
            interaction.message.id,
            self.raid_data
        )

        await interaction.response.defer()

        await self.refresh_embed(
            interaction
        )