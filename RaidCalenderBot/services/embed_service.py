import discord


def create_raid_embed(raid: dict) -> discord.Embed:
    """
    raid = {
        "title": "...",
        "date": "...",
        "time": "...",
        "description": "...",
        "members": [...]
    }
    """

    members = raid.get("members", [])

    if members:
        member_text = "\n".join(
            f"{i}. <@{user_id}>"
            for i, user_id in enumerate(members, start=1)
        )
    else:
        member_text = "아직 참가자가 없습니다."

    embed = discord.Embed(
        title=f"📅 {raid['title']}",
        color=0x57F287
    )

    embed.add_field(
        name="📅 날짜",
        value=raid["date"],
        inline=True
    )

    embed.add_field(
        name="🕒 시간",
        value=raid["time"],
        inline=True
    )

    embed.add_field(
        name="📝 설명",
        value=raid["description"] if raid["description"] else "-",
        inline=False
    )

    embed.add_field(
        name=f"👥 참가자 ({len(members)}명)",
        value=member_text,
        inline=False
    )

    embed.set_footer(
        text="Raid Calendar Bot"
    )

    return embed