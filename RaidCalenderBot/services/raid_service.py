from storage.database import (
    create_raid,
    get_raid,
    update_raid,
)

from services.embed_service import create_raid_embed


def create(message_id: int, title: str, date: str, time: str, description: str):

    raid = {
        "title": title,
        "date": date,
        "time": time,
        "description": description,
        "members": []
    }

    create_raid(message_id, raid)

    return raid


def join(message_id: int, user_id: int):

    raid = get_raid(message_id)

    if raid is None:
        return None, "레이드를 찾을 수 없습니다."

    if user_id in raid["members"]:
        return raid, "이미 참가 중입니다."

    raid["members"].append(user_id)

    update_raid(message_id, raid)

    return raid, None


def leave(message_id: int, user_id: int):

    raid = get_raid(message_id)

    if raid is None:
        return None, "레이드를 찾을 수 없습니다."

    if user_id not in raid["members"]:
        return raid, "참가자가 아닙니다."

    raid["members"].remove(user_id)

    update_raid(message_id, raid)

    return raid, None


def get_embed(message_id: int):

    raid = get_raid(message_id)

    if raid is None:
        return None

    return create_raid_embed(raid)