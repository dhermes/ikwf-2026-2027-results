import club_util
import flowrestling
import usabracketing


def _handle_flowrestling_event(
    event: flowrestling.Event,
    mapped_teams: dict[str, list[club_util.MappedTeam]],
    club_names: frozenset[str],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"flowrestling::{event_id}"

    all_participants = flowrestling.load_all_participants(event_id)
    team_names_set: set[str] = set()
    for participant in all_participants:
        team_name = participant.team_name
        if team_name is not None:
            team_names_set.add(team_name)

    team_names = sorted(team_names_set, key=str.lower)
    mapped_teams[prefixed_event_id] = [
        club_util.MappedTeam(
            event_team_name=team_name, club_name=None, unmatched_reason=None
        )
        for team_name in team_names
    ]


def _handle_flowrestling_events(
    mapped_teams: dict[str, list[club_util.MappedTeam]], club_names: frozenset[str]
) -> None:
    events = flowrestling.get_events()
    for event in events:
        _handle_flowrestling_event(event, mapped_teams, club_names)


def _handle_usabracketing_event(
    event: usabracketing.Event,
    mapped_teams: dict[str, list[club_util.MappedTeam]],
    club_names: frozenset[str],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"usabracketing::{event_id}"
    mapped_teams[prefixed_event_id] = []


def _handle_usabracketing_events(
    mapped_teams: dict[str, list[club_util.MappedTeam]], club_names: frozenset[str]
) -> None:
    events = usabracketing.get_events()
    for event in events:
        _handle_usabracketing_event(event, mapped_teams, club_names)


def main() -> None:
    mapped_teams = club_util.load_mapped_teams()
    rosters = club_util.load_rosters()
    club_names = frozenset(club_info.club_name for club_info in rosters)

    _handle_flowrestling_events(mapped_teams, club_names)
    _handle_usabracketing_events(mapped_teams, club_names)

    club_util.save_mapped_teams(mapped_teams)


if __name__ == "__main__":
    main()
