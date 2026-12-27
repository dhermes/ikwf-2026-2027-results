import club_util


def _normalize_name(team_name: str) -> str:
    normalized = team_name.lower()
    parts = normalized.split()
    return " ".join(parts)


def main() -> None:
    mapped_teams = club_util.load_mapped_teams()
    rosters = club_util.load_rosters()
    club_names = {
        _normalize_name(club_info.club_name): club_info.club_name
        for club_info in rosters
    }

    for event_mapped_teams in mapped_teams.values():
        for mapped_team in event_mapped_teams.values():
            if not mapped_team.match_needed():
                continue

            normalized = _normalize_name(mapped_team.event_team_name)
            prefix_matches = [key for key in club_names if key.startswith(normalized)]
            if len(prefix_matches) != 1:
                continue

            matched_club = prefix_matches[0]
            club_name = club_names[matched_club]
            mapped_team.club_name = club_name

    club_util.save_mapped_teams(mapped_teams)


if __name__ == "__main__":
    main()
