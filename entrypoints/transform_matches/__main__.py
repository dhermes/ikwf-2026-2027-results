import bracket_util
import club_util
import flowrestling
import usabracketing

_USABRACKETING_INVALID_ATHLETE_TEXT = {
    "Alanah Furman (Petersburg Wrestling Club (Central))": (
        "Alanah Furman::Petersburg Wrestling Club (Central)"
    ),
    "Anastasia  Aschbrenner": "Anastasia Aschbrenner::",
    "Ariana Aschbrenner": "Ariana Aschbrenner::",
    "Baron Furman (Petersburg Wrestling Club (Central))": (
        "Baron Furman::Petersburg Wrestling Club (Central)"
    ),
    "Blaise Womas  PreK": "Blaise Womas::",
    "Clara Lauer (Petersburg Wrestling Club (Central))": (
        "Clara Lauer::Petersburg Wrestling Club (Central)"
    ),
    "Colin Burk  1st": "Colin Burk::",
    "Dalton Torkelson ((unattached))": "Dalton Torkelson::(unattached)",
    "Dominick Gould (Jr. Titans (Glenview))": "Dominick Gould::Jr. Titans (Glenview)",
    "ERNEST (ERNIE) PESCATORE (Rockets Wrestling Club)": (
        "ERNEST (ERNIE) PESCATORE::Rockets Wrestling Club"
    ),
    "Harper Saunders ((unattached))": "Harper Saunders::(unattached)",
    "IOANNA (JOJO) KOKKINOS (Rockets Wrestling Club)": (
        "IOANNA (JOJO) KOKKINOS::Rockets Wrestling Club"
    ),
    "James (Hank) Kolzow (Hinsdale Red Devils WC)": (
        "James (Hank) Kolzow::Hinsdale Red Devils WC"
    ),
    "Joseph (JJ) Leopold (Rockford Wrestling Club)": (
        "Joseph (JJ) Leopold::Rockford Wrestling Club"
    ),
    "Keaton Lauer (Petersburg Wrestling Club (Central))": (
        "Keaton Lauer::Petersburg Wrestling Club (Central)"
    ),
    "Madalyn Edwards( (Dupo Quarterback WC)  8th": (
        "Madalyn Edwards(::Dupo Quarterback WC"
    ),
    "Marley Aschbrenner": "Marley Aschbrenner::",
    "Martin (MJ) Groark (Orland Park Pioneers)": (
        "Martin (MJ) Groark::Orland Park Pioneers"
    ),
    "Peter (PJ) Willis (Arlington Cardinals Wrestling Club)": (
        "Peter (PJ) Willis::Arlington Cardinals Wrestling Club"
    ),
    "Rhett Lauer (Petersburg Wrestling Club (Central))": (
        "Rhett Lauer::Petersburg Wrestling Club (Central)"
    ),
    "Ronnie Furman (Petersburg Wrestling Club (Central))": (
        "Ronnie Furman::Petersburg Wrestling Club (Central)"
    ),
    "Sage Aschbrenner": "Sage Aschbrenner::",
    "VICTOR (LEVI) WYTTENBACH (Rockets Wrestling Club)": (
        "VICTOR (LEVI) WYTTENBACH::Rockets Wrestling Club"
    ),
    "Walker Brehm  K": "Walker Brehm::",
    "Waylon Brehm  1st": "Waylon Brehm::",
    "Wyatt Saunders ((unattached))": "Wyatt Saunders::(unattached)",
}
_CUSTOM_DIVISION_MAPPINGS = {
    "flowrestling::27PJQdC1RcWvU6wO": {
        "Elite": bracket_util.Division.SENIOR,
        "Open": bracket_util.Division.SENIOR,
    }
}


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
    custom_division_mapping = _CUSTOM_DIVISION_MAPPINGS.get(prefixed_event_id, {})

    print(f"Mapping matches: {prefixed_event_id} ...")
    mapped_results[prefixed_event_id] = []
    event_mapped_results = mapped_results[prefixed_event_id]
    for csv_result in csv_results:
        mapped_result = flowrestling.map_csv_result(
            csv_result, participant_map, custom_division_mapping=custom_division_mapping
        )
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

    participants = usabracketing.load_all_participants(event.event_id)
    html_results = usabracketing.load_result_html(event.event_id)

    print(f"Mapping matches: {prefixed_event_id} ...")
    mapped_results[prefixed_event_id] = usabracketing.parse_tournament_rounds(
        html_results,
        participants,
        invalid_athlete_text=_USABRACKETING_INVALID_ATHLETE_TEXT,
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
    mapped_athletes = club_util.load_mapped_athletes()

    _handle_flowrestling_events(mapped_results)
    _handle_usabracketing_events(mapped_results)

    for event_id, result_rows in mapped_results.items():
        event_mapped_athletes = mapped_athletes[event_id]
        for result in result_rows:
            if result.winning_participant not in event_mapped_athletes:
                raise ValueError(
                    "Unknown participant", result.winning_participant, event_id
                )
            if result.losing_participant not in event_mapped_athletes:
                raise ValueError(
                    "Unknown participant", result.losing_participant, event_id
                )

    bracket_util.save_mapped_results(mapped_results)


if __name__ == "__main__":
    main()
