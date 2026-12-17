import bracket_util
import club_util
import flowrestling


def _handle_flowrestling_event(
    event: flowrestling.Event,
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
    mapped_results: dict[str, list[bracket_util.Result]],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"flowrestling::{event_id}"
    event_mapped_results = mapped_results[prefixed_event_id]
    event_mapped_athletes = mapped_athletes[prefixed_event_id]

    for result in event_mapped_results:
        bracket_util.JoinedResult.from_result(
            prefixed_event_id,
            event.event_date,
            event.name,
            result,
            event_mapped_athletes,
        )


def _handle_flowrestling_events(
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
    mapped_results: dict[str, list[bracket_util.Result]],
) -> None:
    events = flowrestling.get_events()
    for event in events:
        _handle_flowrestling_event(event, mapped_athletes, mapped_results)


def main() -> None:
    mapped_results = bracket_util.load_mapped_results()
    mapped_athletes = club_util.load_mapped_athletes()

    _handle_flowrestling_events(mapped_athletes, mapped_results)


if __name__ == "__main__":
    main()
