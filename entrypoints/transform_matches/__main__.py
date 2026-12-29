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
    "Oliver D\u2006erhake (Quincy Little Raiders Wrestling Club)  (N/A)": (
        "Oliver D\u2006erhake::Quincy Little Raiders Wrestling Club"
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
    "Shane Allen  (4th)": "Shane Allen::",
    "VICTOR (LEVI) WYTTENBACH (Rockets Wrestling Club)": (
        "VICTOR (LEVI) WYTTENBACH::Rockets Wrestling Club"
    ),
    "Walker Brehm  K": "Walker Brehm::",
    "Waylon Brehm  1st": "Waylon Brehm::",
    "Wyatt Saunders ((unattached))": "Wyatt Saunders::(unattached)",
}
_CUSTOM_DIVISION_MAPPINGS: dict[
    str, dict[tuple[str, str | None], bracket_util.Division]
] = {
    "flowrestling::27PJQdC1RcWvU6wO": {
        ("Elite", None): bracket_util.Division.SENIOR,
        ("Open", None): bracket_util.Division.SENIOR,
    },
    "flowrestling::2HvBLPzlOlSwjyWP": {
        ("Girls Group 1", " 83"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", " 84"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", " 85"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", " 86"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", " 87"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", " 88"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", " 89"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", " 90"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", " 91"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", " 92"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", " 93"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", " 94"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", " 95"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", " 96"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", " 97"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", " 98"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 2", " 100"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 101"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 102"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 103"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls Group 2", " 104"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 105"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 106"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls Group 2", " 107"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 108"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 109"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 110"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 111"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 112"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", " 99"): bracket_util.Division.GIRLS_NOVICE,
    },
    "flowrestling::2N8qEqcrLV6HPmaZ": {
        ("Girls", "G-1"): bracket_util.Division.GIRLS_TOT,
        ("Girls", "G-10"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "G-11"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "G-12"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "G-13"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-14"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "G-15"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "G-16"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "G-17"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-18"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-19"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-2"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls", "G-20"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-21"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-22"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "G-23"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-24"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-25"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-26"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-27"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-28"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-29"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-3"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "G-30"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-31"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-32"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "G-4"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "G-5"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "G-6"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls", "G-7"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls", "G-8"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "G-9"): bracket_util.Division.GIRLS_NOVICE,
    },
    "usabracketing::4fa1b4ba-5f02-4899-bd38-56cde9a63cce": {
        ("Girls Group 1", "A"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", "B"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", "C"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", "D"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "E"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", "F"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "G"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", "H"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", "I"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "J"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "K"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "L"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls Group 1", "M"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "N"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "O"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "P"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "Q"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "R"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "S"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "T"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "U"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 1", "V"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls Group 2", "BA"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BB"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BC"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls Group 2", "BD"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BE"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BF"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BG"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BH"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BI"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BJ"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BK"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BL"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BM"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "BN"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "W"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls Group 2", "X"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls Group 2", "Y"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls Group 2", "Z"): bracket_util.Division.GIRLS_SENIOR,
    },
    "usabracketing::da9f663c-d93c-4425-a725-93732bd1fb2c": {
        ("Girls", "A"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls", "B"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls", "C"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "D"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "E"): bracket_util.Division.GIRLS_BANTAM,
        ("Girls", "F"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "G"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "H"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "I"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "J"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "K"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "L"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "M"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "N"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "O"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "P"): bracket_util.Division.GIRLS_INTERMEDIATE,
        ("Girls", "Q"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "R"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "S"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "T"): bracket_util.Division.GIRLS_NOVICE,
        ("Girls", "U"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "V"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "W"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "X"): bracket_util.Division.GIRLS_SENIOR,
        ("Girls", "Y"): bracket_util.Division.GIRLS_SENIOR,
    },
}


def _handle_flowrestling_event(
    event: flowrestling.Event, mapped_results: dict[str, list[bracket_util.Result]]
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"flowrestling::{event_id}"
    if prefixed_event_id in mapped_results:
        print(f"Matches already mapped: {prefixed_event_id}")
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
        print(f"Matches already mapped: {prefixed_event_id}")
        return

    participants = usabracketing.load_all_participants(event.event_id)
    html_results = usabracketing.load_result_html(event.event_id)
    custom_division_mapping = _CUSTOM_DIVISION_MAPPINGS.get(prefixed_event_id, {})

    print(f"Mapping matches: {prefixed_event_id} ...")
    mapped_results[prefixed_event_id] = usabracketing.parse_tournament_rounds(
        html_results,
        participants,
        invalid_athlete_text=_USABRACKETING_INVALID_ATHLETE_TEXT,
        custom_division_mapping=custom_division_mapping,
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
