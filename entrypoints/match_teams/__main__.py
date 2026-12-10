import club_util
import flowrestling
import usabracketing


def _handle_flowrestling_events(
    mapped_teams: dict[str, list[club_util.MappedTeam]],
) -> None:
    events = flowrestling.get_events()
    for event in events:
        event_id = event.event_id
        prefixed_event_id = f"flowrestling::{event_id}"
        mapped_teams[prefixed_event_id] = []


def _handle_usabracketing_events(
    mapped_teams: dict[str, list[club_util.MappedTeam]],
) -> None:
    events = usabracketing.get_events()
    for event in events:
        event_id = event.event_id
        prefixed_event_id = f"usabracketing::{event_id}"
        mapped_teams[prefixed_event_id] = []


def main() -> None:
    mapped_teams = club_util.load_mapped_teams()

    _handle_flowrestling_events(mapped_teams)
    _handle_usabracketing_events(mapped_teams)

    club_util.save_mapped_teams(mapped_teams)


if __name__ == "__main__":
    main()
