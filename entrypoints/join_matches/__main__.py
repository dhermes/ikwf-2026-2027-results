import bracket_util
import club_util
import flowrestling
import usabracketing


def _handle_flowrestling_event(
    event: flowrestling.Event,
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
    mapped_results: dict[str, list[bracket_util.Result]],
    joined_results: list[bracket_util.JoinedResult],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"flowrestling::{event_id}"
    event_mapped_results = mapped_results[prefixed_event_id]
    event_mapped_athletes = mapped_athletes[prefixed_event_id]

    for result in event_mapped_results:
        joined_result = bracket_util.JoinedResult.from_result(
            prefixed_event_id,
            event.event_date,
            event.name,
            result,
            event_mapped_athletes,
        )
        joined_results.append(joined_result)


def _handle_flowrestling_events(
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
    mapped_results: dict[str, list[bracket_util.Result]],
    joined_results: list[bracket_util.JoinedResult],
) -> None:
    events = flowrestling.get_events()
    for event in events:
        _handle_flowrestling_event(
            event, mapped_athletes, mapped_results, joined_results
        )


def _handle_usabracketing_event(
    event: usabracketing.Event,
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
    mapped_results: dict[str, list[bracket_util.Result]],
    joined_results: list[bracket_util.JoinedResult],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"usabracketing::{event_id}"
    event_mapped_results = mapped_results[prefixed_event_id]
    event_mapped_athletes = mapped_athletes[prefixed_event_id]

    for result in event_mapped_results:
        joined_result = bracket_util.JoinedResult.from_result(
            prefixed_event_id,
            event.event_date,
            event.name,
            result,
            event_mapped_athletes,
        )
        joined_results.append(joined_result)


def _handle_usabracketing_events(
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
    mapped_results: dict[str, list[bracket_util.Result]],
    joined_results: list[bracket_util.JoinedResult],
) -> None:
    events = usabracketing.get_events()
    for event in events:
        _handle_usabracketing_event(
            event, mapped_athletes, mapped_results, joined_results
        )


def main() -> None:
    mapped_results = bracket_util.load_mapped_results()
    mapped_athletes = club_util.load_mapped_athletes()
    joined_results: list[bracket_util.JoinedResult] = []

    _handle_flowrestling_events(mapped_athletes, mapped_results, joined_results)
    _handle_usabracketing_events(mapped_athletes, mapped_results, joined_results)

    bracket_util.save_joined_results(joined_results)


if __name__ == "__main__":
    main()
