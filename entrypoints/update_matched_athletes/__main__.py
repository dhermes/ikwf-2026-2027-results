import club_util


def _get_athlete_map() -> dict[str, club_util.ClubAthlete]:
    rosters = club_util.load_rosters()
    athlete_map: dict[str, str] = {}
    for club_info in rosters:
        for athlete in club_info.athletes:
            usaw_number = athlete.usaw_number
            if usaw_number in athlete_map:
                raise KeyError("Duplicate key", usaw_number)

            athlete_map[usaw_number] = club_util.ClubAthlete.from_athlete(
                club_info.club_name, athlete
            )

    return athlete_map


def main() -> None:
    """Update name/team/IKWF age based on USAW match"""
    athlete_map = _get_athlete_map()

    mapped_athletes = club_util.load_mapped_athletes()

    for event_mapped_athletes in mapped_athletes.values():
        for mapped_athlete in event_mapped_athletes.values():
            if mapped_athlete.athlete is None:
                continue

            usaw_number = mapped_athlete.athlete.usaw_number
            current_athlete = athlete_map.get(usaw_number)
            if current_athlete is None:
                mapped_athlete.athlete.club_name = "[ATHLETE]: No longer on a roster"
                continue

            mapped_athlete.athlete = current_athlete

    club_util.save_mapped_athletes(mapped_athletes)


if __name__ == "__main__":
    main()
