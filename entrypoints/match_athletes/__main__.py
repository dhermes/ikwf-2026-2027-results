import club_util
import flowrestling
import usabracketing


def _handle_flowrestling_event(
    event: flowrestling.Event,
    roster_map: dict[str, club_util.ClubInfo],
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
) -> None:
    pass


def _handle_flowrestling_events(
    roster_map: dict[str, club_util.ClubInfo],
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
) -> None:
    events = flowrestling.get_events()
    for event in events:
        _handle_flowrestling_event(event, roster_map, mapped_teams, mapped_athletes)


def _handle_usabracketing_event(
    event: usabracketing.Event,
    roster_map: dict[str, club_util.ClubInfo],
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
) -> None:
    pass


def _handle_usabracketing_events(
    roster_map: dict[str, club_util.ClubInfo],
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
) -> None:
    events = usabracketing.get_events()
    for event in events:
        _handle_usabracketing_event(event, roster_map, mapped_teams, mapped_athletes)


def main() -> None:
    rosters = club_util.load_rosters()
    roster_map = {club_info.club_name: club_info for club_info in rosters}
    if len(roster_map) != len(rosters):
        raise ValueError("Duplicate club name")

    mapped_teams = club_util.load_mapped_teams()
    mapped_athletes = club_util.load_mapped_athletes()

    _handle_flowrestling_events(roster_map, mapped_teams, mapped_athletes)
    _handle_usabracketing_events(roster_map, mapped_teams, mapped_athletes)


if __name__ == "__main__":
    main()
