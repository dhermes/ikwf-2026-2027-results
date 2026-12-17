import bracket_util
import flowrestling
import usabracketing


def _handle_flowrestling_event(
    event: flowrestling.Event, mapped_results: dict[str, list[bracket_util.Result]]
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"flowrestling::{event_id}"
    if prefixed_event_id in mapped_results:
        print(f"Matches already mappend: {prefixed_event_id}")
        return

    participants = flowrestling.load_all_participants(event.event_id)
    participant_map = flowrestling.make_participant_map(participants)
    csv_results = flowrestling.load_results_csv(event.event_id)

    print(f"Mapping matches: {prefixed_event_id} ...")
    mapped_results[prefixed_event_id] = []
    event_mapped_results = mapped_results[prefixed_event_id]
    for csv_result in csv_results:
        mapped_result = flowrestling.map_csv_result(csv_result, participant_map)
        if mapped_result is not None:
            event_mapped_results.append(mapped_result)

    print(f"Mapped matches: {prefixed_event_id}")


def _handle_flowrestling_events(
    mapped_results: dict[str, list[bracket_util.Result]],
) -> None:
    events = flowrestling.get_events()
    for event in events:
        _handle_flowrestling_event(event, mapped_results)


def _handle_usabracketing_event(
    event: usabracketing.Event, mapped_results: dict[str, list[bracket_util.Result]]
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"usabracketing::{event_id}"
    if prefixed_event_id in mapped_results:
        print(f"Matches already mappend: {prefixed_event_id}")
        return

    html_results = usabracketing.load_result_html(event.event_id)

    print(f"Mapping matches: {prefixed_event_id} ...")
    mapped_results[prefixed_event_id] = usabracketing.parse_tournament_rounds(
        html_results
    )
    print(f"Mapped matches: {prefixed_event_id}")


def _handle_usabracketing_events(
    mapped_results: dict[str, list[bracket_util.Result]],
) -> None:
    events = usabracketing.get_events()
    for event in events:
        _handle_usabracketing_event(event, mapped_results)


def main() -> None:
    mapped_results = bracket_util.load_mapped_results()

    _handle_flowrestling_events(mapped_results)
    _handle_usabracketing_events(mapped_results)

    bracket_util.save_mapped_results(mapped_results)


if __name__ == "__main__":
    main()
