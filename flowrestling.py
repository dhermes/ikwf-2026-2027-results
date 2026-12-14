import datetime
import json
import pathlib
import random
import time
import urllib.parse

import bs4
import pydantic
import requests

_HERE = pathlib.Path(__file__).resolve().parent
_CONTENT_TYPE_HTML = "text/html; charset=utf-8"
_CONTENT_TYPE_PLAINTEXT = "text/plain;charset=UTF-8"
_CONTENT_TYPE_XCOMPONENT = "text/x-component"


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class Event(_ForbidExtra):
    event_id: str
    name: str
    event_date: datetime.date


def get_events() -> list[Event]:
    return [
        Event(
            event_id="2qdBO57fZBD6dGNa",
            name="Lawrence County Terry Hoke Tournament",
            event_date="2026-12-06",
        ),
        Event(
            event_id="2zp4eg9XWhv9xjy5",
            name="2026 Xtreme Challenge",
            event_date="2026-12-06",
        ),
        Event(
            event_id="2Ae7hSb1Lj7AQlvi",
            name="2026 Mick Ruettiger Invitational",
            event_date="2026-12-06",
        ),
        Event(
            event_id="2yWflIDS1P1Zxtz5",
            name="2026 Oak Forest Green and White",
            event_date="2026-12-06",
        ),
        Event(
            event_id="2Gnic3VWuywyNy1B",
            name="Elias George Kids Club Tournament",
            event_date="2026-12-06",
        ),
        Event(
            event_id="2EI8aEvo0RSDNnLN",
            name="Lil` Coalers Clash",
            event_date="2026-12-06",
        ),
        Event(
            event_id="2L2p69DTiIkEM0nD", name="Tiger Takedown", event_date="2026-12-06"
        ),
        Event(
            event_id="2N8qEqcrLV6HPmaZ",
            name="2026 O`Fallon Beginners/Girls Open",
            event_date="2026-12-12",
        ),
        Event(
            event_id="2JmaFOJEiEwxZ0vC",
            name="Mattoon Beginner Tournament",
            event_date="2026-12-12",
        ),
        Event(
            event_id="2Pwlqtk9S5vAoQ9B", name="Roxana Rumble", event_date="2026-12-12"
        ),
        Event(
            event_id="2OuadBVoUYkKXVIY", name="Titan Rumble", event_date="2026-12-13"
        ),
        Event(
            event_id="2CREUZuxztwFHuRg",
            name="Countdown to Christmas DGWC",
            event_date="2026-12-13",
        ),
        Event(
            event_id="2RYrTCXrr2ixDg7p",
            name="2026 Orland Park Pioneer KickOff Classic",
            event_date="2026-12-13",
        ),
        Event(
            event_id="2Uo4ZhHBg4NnLo4l",
            name="Belvidere Bandit Brawl",
            event_date="2026-12-13",
        ),
        Event(
            event_id="2akC1JCGOlxAWaXR",
            name="2026 Big Bash Beginner Bash",
            event_date="2026-12-13",
        ),
        Event(
            event_id="2jlecJT0qFgu21dd",
            name="2026 Beat the Streets Youth Brawl",
            event_date="2026-12-13",
        ),
        Event(
            event_id="2mYNRGtM3QJQuQQj",
            name="2026 Force Challenge 20",
            event_date="2026-12-13",
        ),
        Event(
            event_id="2cSntACDa59GwyGy",
            name="Rumble On The Red 2026",
            event_date="2026-12-13",
        ),
        Event(
            event_id="26A8Kch0ulPnWwaL", name="Aces Rumble `26", event_date="2026-12-13"
        ),
        Event(
            event_id="2v1yw7Pm3AtLnSIR",
            name="John Nagy Throwdown 2026",
            event_date="2026-12-13",
        ),
    ]


def _get_landing_page_html(session: requests.Session, event_id: str) -> bytes:
    quoted_event_id = urllib.parse.quote(event_id)
    url = f"https://www.flowrestling.org/events/{quoted_event_id}/information"
    headers = {"User-Agent": "node"}
    response = session.get(url, headers=headers)

    if response.status_code != 200:
        raise ValueError("Unexpected response status", event_id, response.status_code)
    content_type = response.headers.get("Content-Type")
    if content_type != _CONTENT_TYPE_HTML:
        raise ValueError("Unexpected content type", event_id, content_type)

    return response.content


def _get_event_name(session: requests.Session, event_id: str) -> str:
    html = _get_landing_page_html(session, event_id)
    soup = bs4.BeautifulSoup(html, features="html.parser")

    all_h2 = soup.find_all("h2")
    if len(all_h2) != 1:
        raise ValueError("Expected exactly one <h2>", event_id, len(all_h2))

    h2 = all_h2[0]
    return h2.text.strip()


class Participant(_ForbidExtra):
    id_: str = pydantic.Field(alias="id")
    person_id: str | None = pydantic.Field(alias="personId")
    image_url: str | None = pydantic.Field(alias="imageUrl")
    first_name: str = pydantic.Field(alias="firstName")
    last_name: str | None = pydantic.Field(alias="lastName")
    grade: str | None
    division: str
    weight_class: str | None = pydantic.Field(alias="weightClass")
    state: str | None
    team_id: str | None = pydantic.Field(alias="teamId")
    team_name: str | None = pydantic.Field(alias="teamName")
    team_abbreviation: str | None = pydantic.Field(alias="teamAbbreviation")
    is_unattached: bool = pydantic.Field(alias="isUnattached")
    current_placement: str | None = pydantic.Field(alias="currentPlacement")
    current_placement_status: str | None = pydantic.Field(
        alias="currentPlacementStatus"
    )
    actual_weight: float | None = pydantic.Field(alias="actualWeight")
    arena_wrestler_id: str = pydantic.Field(alias="arenaWrestlerId")
    sub_event_name: str | None = pydantic.Field(alias="subEventName")
    arena_division_ids: list[str] = pydantic.Field(alias="arenaDivisionIds")
    bracket_ids: list[str] = pydantic.Field(alias="bracketIds")
    bracket_name: str | None = pydantic.Field(alias="bracketName")
    legacy_core_person_id: str | None = pydantic.Field(alias="legacyCorePersonId")
    is_bracket_available: bool = pydantic.Field(alias="isBracketAvailable")
    claimed_by_user_id: str | None = pydantic.Field(alias="claimedByUserId")

    def full_name(self) -> str:
        name_parts = [self.first_name]
        if self.last_name is not None:
            name_parts.append(self.last_name)

        name = " ".join(name_parts)
        return name.strip()


class _AppliedFilter(_ForbidExtra):
    pass


class _ParticipantsPage(_ForbidExtra):
    items: list[Participant]
    total: int
    applied_filters: list[_AppliedFilter] = pydantic.Field(alias="appliedFilters")


class _Participants(pydantic.RootModel[list[Participant]]):
    pass


def _get_participants_page(
    session: requests.Session, event_id: str, offset: int
) -> tuple[list[Participant], int]:
    quoted_event_id = urllib.parse.quote(event_id)
    url = f"https://www.flowrestling.org/events/{quoted_event_id}/participants"
    headers = {
        "Accept": _CONTENT_TYPE_XCOMPONENT,
        "Content-Type": _CONTENT_TYPE_PLAINTEXT,
        "Next-Action": "7fcdd0fe3acc636ac5ec1e9df36341c1cc585549ac",
        "User-Agent": "node",
        "Referer": url,
    }
    json_body = [
        {
            "site": 2,
            "slug": "flowrestling",
            "gates": {
                "matCenter": True,
                "scoutingReports": True,
                "freeScoutingReports": False,
                "scoutingReportTour": True,
                "scoutingReportMatchStyle": True,
                "scoutingReportCollapsibleSections": True,
                "bracketOneBoard": True,
                "hsRankingsPage": True,
                "claimLine": True,
                "dualTracker": False,
                "dualResultsTableText": True,
                "resultsGroupPicker": True,
                "boutScheduleBigScreen": True,
                "teamPanel": True,
                "varsityNextGen": False,
                "varsityResultsContinuousNav": False,
                "vodPlayer": False,
            },
        },
        event_id,
        {"filters": []},
        offset,
    ]

    json_body_str = json.dumps(json_body)
    response = session.post(url, data=json_body_str, headers=headers)
    if response.status_code != 200:
        raise ValueError("Unexpected response status", event_id, response.status_code)
    content_type = response.headers.get("Content-Type")
    if content_type != _CONTENT_TYPE_XCOMPONENT:
        raise ValueError("Unexpected content type", event_id, content_type)

    response_bytes = response.content
    parts = response_bytes.split(b"\n", 1)
    if not (len(parts) == 2 and parts[1].startswith(b"1:{")):
        raise ValueError("Unexpected format", event_id, len(parts))

    json_participants = parts[1][2:]
    participants_page = _ParticipantsPage.model_validate_json(json_participants)
    return participants_page.items, participants_page.total


def get_all_participants(session: requests.Session, event_id: str) -> list[Participant]:
    offset = 0
    all_participants: list[Participant] = []
    total_participants = None

    # NOTE: Choose a bounded `for` loop over a `while` loop.
    fetched_all = False
    for _ in range(10000):
        participants, total = _get_participants_page(session, event_id, offset)
        if offset == 0:
            total_participants = total
        else:
            if total_participants != total:
                raise ValueError(
                    "Mismatched total", event_id, total, total_participants
                )

        all_participants.extend(participants)
        if len(all_participants) == total_participants:
            fetched_all = True
            break
        if len(all_participants) > total_participants:
            raise ValueError(
                "Too many participants",
                event_id,
                len(all_participants),
                total_participants,
            )

        # Prepare for next iteration
        sleep_time = 0.1 + 0.1 * random.random()
        time.sleep(sleep_time)
        offset += 100

    if not fetched_all:
        raise ValueError("Exceeded maximum number of iterations")

    return all_participants


def save_all_participants(session: requests.Session, event: Event) -> None:
    filename = _HERE / "_raw-data" / "flowrestling" / f"{event.event_id}.json"
    filename_relative = filename.relative_to(_HERE)
    if filename.exists():
        print(f"./{filename_relative} already exists")
        return

    event_name = _get_event_name(session, event.event_id)
    if event_name != event.name:
        raise ValueError("Mismatched event name", event_name, event.event_id)

    print(f"Fetching ./{filename_relative} ...")
    all_participants = get_all_participants(session, event.event_id)
    to_serialize = _Participants(root=all_participants)
    as_json = to_serialize.model_dump_json(indent=2)

    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
    print(f"Saved ./{filename_relative}")


def load_all_participants(event_id: str) -> list[Participant]:
    filename = _HERE / "_raw-data" / "flowrestling" / f"{event_id}.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _Participants.model_validate_json(as_json)
    return validated.root


def get_results_csv(session: requests.Session, event_id: str) -> bytes:
    quoted_event_id = urllib.parse.quote(event_id)
    url = f"https://www.flowrestling.org/events/{quoted_event_id}/results"
    headers = {
        "Accept": _CONTENT_TYPE_XCOMPONENT,
        "Content-Type": _CONTENT_TYPE_PLAINTEXT,
        "Next-Action": "7fa93ca38285564ea0ebc1b105712fdf9e8971b8c1",
        "User-Agent": "node",
        "Referer": url,
    }
    json_body = [
        {
            "site": 2,
            "slug": "flowrestling",
            "gates": {
                "matCenter": True,
                "scoutingReports": True,
                "freeScoutingReports": False,
                "scoutingReportTour": True,
                "scoutingReportMatchStyle": True,
                "scoutingReportCollapsibleSections": True,
                "bracketOneBoard": True,
                "hsRankingsPage": True,
                "claimLine": True,
                "dualTracker": False,
                "dualResultsTableText": True,
                "resultsGroupPicker": True,
                "boutScheduleBigScreen": True,
                "teamPanel": True,
                "varsityNextGen": False,
                "varsityResultsContinuousNav": False,
                "vodPlayer": False,
            },
        },
        event_id,
    ]
    json_body_str = json.dumps(json_body)
    response = session.post(url, data=json_body_str, headers=headers)
    if response.status_code != 200:
        raise ValueError("Unexpected response status", event_id, response.status_code)
    content_type = response.headers.get("Content-Type")
    if content_type != _CONTENT_TYPE_XCOMPONENT:
        raise ValueError("Unexpected content type", event_id, content_type)

    response_bytes = response.content
    parts = response_bytes.split(b"\n", 1)
    if not (len(parts) == 2 and parts[1].startswith(b"2:")):
        raise ValueError("Unexpected format", event_id, len(parts))

    csv_results_with_extra = parts[1][2:]
    extra, csv_results = csv_results_with_extra.split(b",", 1)
    if not (extra.startswith(b"T") and len(extra) == 6):
        raise ValueError("Unexpected data header", event_id, extra)

    if not csv_results.endswith(b'1:"$2"\n'):
        raise ValueError("Unexpected trailing content", event_id, csv_results[-7:])

    return csv_results[:-7]


def save_results_csv(session: requests.Session, event_id: str) -> None:
    filename = _HERE / "_raw-data" / "flowrestling" / f"{event_id}.csv"
    filename_relative = filename.relative_to(_HERE)
    if filename.exists():
        print(f"./{filename_relative} already exists")
        return

    print(f"Fetching ./{filename_relative} ...")
    csv_results = get_results_csv(session, event_id)
    with open(filename, "wb") as file_obj:
        file_obj.write(csv_results)
    print(f"Saved ./{filename_relative}")
