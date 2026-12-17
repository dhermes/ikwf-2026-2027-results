import club_util


def _normalize_name(athlete_name: str) -> None:
    # NOTE: This may differ from (and is not intended to match the behavior of)
    #       `entrypoints.match_athletes._normalize_name()`. The goal is to
    #       be HIGHLY confident that the name is unique within the entire IKWF.
    normalized = athlete_name.lower()
    normalized = normalized.replace("`", "")
    normalized = normalized.replace("\u2019", "")
    normalized = normalized.replace("?", "")
    normalized = normalized.replace("'", "")
    normalized = normalized.replace("(", "")
    normalized = normalized.replace(")", "")
    normalized = normalized.replace(".", "")
    normalized = normalized.replace(",", "")
    normalized = normalized.replace("-", " ")
    normalized = normalized.replace("/", " ")
    normalized = normalized.replace("\xe9", "e")
    parts = normalized.split()
    return " ".join(parts)


def _get_athlete_map() -> dict[str, club_util.ClubAthlete]:
    rosters = club_util.load_rosters()
    with_duplicates: dict[str, list[club_util.ClubAthlete]] = {}
    for club_info in rosters:
        for athlete in club_info.athletes:
            key = _normalize_name(athlete.name)

            with_duplicates.setdefault(key, [])
            with_duplicates[key].append(
                club_util.ClubAthlete.from_athlete(club_info.club_name, athlete)
            )

    athlete_map = {
        key: value[0] for key, value in with_duplicates.items() if len(value) == 1
    }
    return athlete_map


def main() -> None:
    """Allow out-of-bounds matching for athletes to the "wrong" team"""
    athlete_map = _get_athlete_map()

    mapped_athletes = club_util.load_mapped_athletes()

    for event_mapped_athletes in mapped_athletes.values():
        for mapped_athlete in event_mapped_athletes.values():
            if not mapped_athlete.match_needed():
                continue

            key = _normalize_name(mapped_athlete.event_athlete_name)
            current_athlete = athlete_map.get(key)
            if current_athlete is None:
                continue

            mapped_athlete.athlete = current_athlete

    club_util.save_mapped_athletes(mapped_athletes)


if __name__ == "__main__":
    main()
