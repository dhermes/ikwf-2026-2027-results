import club_util
import flowrestling
import usabracketing


def _handle_flowrestling_event(
    event: flowrestling.Event,
    mapped_teams: dict[str, list[club_util.MappedTeam]],
    rosters: list[club_util.ClubInfo],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"flowrestling::{event_id}"
    mapped_teams[prefixed_event_id] = []


def _handle_flowrestling_events(
    mapped_teams: dict[str, list[club_util.MappedTeam]],
    rosters: list[club_util.ClubInfo],
) -> None:
    events = flowrestling.get_events()
    for event in events:
        _handle_flowrestling_event(event, mapped_teams, rosters)


def _handle_usabracketing_event(
    event: usabracketing.Event,
    mapped_teams: dict[str, list[club_util.MappedTeam]],
    rosters: list[club_util.ClubInfo],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"usabracketing::{event_id}"
    mapped_teams[prefixed_event_id] = []


def _handle_usabracketing_events(
    mapped_teams: dict[str, list[club_util.MappedTeam]],
    rosters: list[club_util.ClubInfo],
) -> None:
    events = usabracketing.get_events()
    for event in events:
        _handle_usabracketing_event(event, mapped_teams, rosters)


def main() -> None:
    mapped_teams = club_util.load_mapped_teams()
    rosters = club_util.load_rosters()

    _handle_flowrestling_events(mapped_teams, rosters)
    _handle_usabracketing_events(mapped_teams, rosters)

    club_util.save_mapped_teams(mapped_teams)


if __name__ == "__main__":
    main()
