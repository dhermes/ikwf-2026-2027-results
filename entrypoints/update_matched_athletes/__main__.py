import club_util


def _get_athlete_map() -> dict[str, club_util.ClubAthlete]:
    rosters = club_util.load_rosters()
    athlete_map: dict[str, str] = {}
    for club_info in rosters:
        for athlete in club_info.athletes:
            usaw_number = athlete.usaw_number
            if usaw_number in athlete_map:
                raise KeyError("Duplicate key", usaw_number)

            athlete_map[usaw_number] = club_util.ClubAthlete(
                usaw_number=athlete.usaw_number,
                name=athlete.name,
                ikwf_age=athlete.ikwf_age,
                club_name=club_info.club_name,
            )

    return athlete_map


def main() -> None:
    athlete_map = _get_athlete_map()

    mapped_athletes = club_util.load_mapped_athletes()

    for event_mapped_athletes in mapped_athletes.values():
        for mapped_athlete in event_mapped_athletes.values():
            if mapped_athlete.athlete is None:
                continue

            usaw_number = mapped_athlete.athlete.usaw_number
            current_athlete = athlete_map.get(usaw_number)
            if current_athlete is None:
                print(f"Mapped athlete is no longer on a roster: {usaw_number}")
                continue

            mapped_athlete.athlete = current_athlete

    club_util.save_mapped_athletes(mapped_athletes)


if __name__ == "__main__":
    main()
