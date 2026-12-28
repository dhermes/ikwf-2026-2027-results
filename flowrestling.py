import csv
import datetime
import decimal
import enum
import json
import pathlib
import random
import time
import urllib.parse
from typing import Any

import bs4
import pydantic
import requests

import bracket_util

_HERE = pathlib.Path(__file__).resolve().parent
_CONTENT_TYPE_HTML = "text/html; charset=utf-8"
_CONTENT_TYPE_PLAINTEXT = "text/plain;charset=UTF-8"
_CONTENT_TYPE_XCOMPONENT = "text/x-component"
_NEXT_ACTION_PARTICIPANTS = "7fbb614931bf71f4c4d33db262fb035016f0b68c16"
_NEXT_ACTION_RESULTS_CSV = "7fbfdbe91456acc0ef0499313902c404f4c1227d1a"
_FORFEIT_KEY = "Forfeit::"
_EMPTY_LOSER_KEY = "::"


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
        Event(
            event_id="2tGG8IKVYVaIqNwq",
            name="2026 Yeti Bash/Morris Kids WC",
            event_date="2026-12-19",
        ),
        Event(
            event_id="2HvBLPzlOlSwjyWP",
            name="2026 Edwardsville Open",
            event_date="2026-12-19",
        ),
        Event(
            event_id="27PJQdC1RcWvU6wO",
            name="2026 Joe Tholl Sr. ELITE/OPEN",
            event_date="2026-12-20",
        ),
        Event(
            event_id="2dj8tEgNCkSI314T",
            name="2026 Mat Rat Invitational",
            event_date="2026-12-20",
        ),
        Event(
            event_id="2a6AUc4XZdmQeoso",
            name="Clinton Christmas Challenge Wrestle for the Ring",
            event_date="2026-12-20",
        ),
        Event(
            event_id="2iwrlxTSCp5y9Fwf",
            name="Cumberland Kids Open 2026",
            event_date="2026-12-20",
        ),
        Event(
            event_id="2n4uz7z2vDWoVJbK",
            name="Peyton Smith Kids Open",
            event_date="2026-12-20",
        ),
        Event(
            event_id="2n6jQWL3UHLy0oam",
            name="Pop Keeler Tournament",
            event_date="2026-12-20",
        ),
        Event(
            event_id="28L783jFDRngpFoJ",
            name="Stillman Valley Holiday Tournament",
            event_date="2026-12-20",
        ),
        Event(
            event_id="27aWUL29FDrsY1kG",
            name="2026 Betty Martinez Memorial",
            event_date="2026-12-27",
        ),
        Event(
            event_id="2W01hytkGrJ0XdZP",
            name="2026 Naperville Reindeer Rumble",
            event_date="2026-12-27",
        ),
        Event(
            event_id="25Q3CiwIfCaonS1H",
            name="Crawford County Open",
            event_date="2026-12-27",
        ),
        Event(
            event_id="2CXZl4zCQ7RM7WmB", name="DC Bolts Bash", event_date="2026-12-27"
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
    actual_weight: decimal.Decimal | None = pydantic.Field(alias="actualWeight")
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

    def key(self) -> str:
        full_name = self.full_name()
        team_name = self.team_name or ""
        return bracket_util.get_participant_key(
            full_name=full_name, team_name=team_name
        )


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
        "Next-Action": _NEXT_ACTION_PARTICIPANTS,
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


def _get_all_participants(
    session: requests.Session, event_id: str
) -> list[Participant]:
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
    all_participants = _get_all_participants(session, event.event_id)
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


def make_participant_map(
    participants: list[Participant],
) -> dict[str, list[Participant]]:
    participant_map: dict[str, list[Participant]] = {}
    for participant in participants:
        key = participant.key()
        if key == _FORFEIT_KEY:
            continue

        participant_map.setdefault(key, [])
        # NOTE: This allows for cross-bracketing
        participant_map[key].append(participant)

    for match_list in participant_map.values():
        person_ids = set(participant.person_id for participant in match_list)
        if len(person_ids) != 1:
            raise NotImplementedError(
                "Expected exactly one person ID for cross-bracketing"
            )

    return participant_map


def _get_results_csv(session: requests.Session, event_id: str) -> bytes:
    quoted_event_id = urllib.parse.quote(event_id)
    url = f"https://www.flowrestling.org/events/{quoted_event_id}/results"
    headers = {
        "Accept": _CONTENT_TYPE_XCOMPONENT,
        "Content-Type": _CONTENT_TYPE_PLAINTEXT,
        "Next-Action": _NEXT_ACTION_RESULTS_CSV,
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
    if not (extra.startswith(b"T") and len(extra) in (5, 6)):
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
    csv_results = _get_results_csv(session, event_id)
    with open(filename, "wb") as file_obj:
        file_obj.write(csv_results)
    print(f"Saved ./{filename_relative}")


def _clean_result_value(value: Any) -> str:
    if not isinstance(value, str):
        raise TypeError("Expected string", value)

    if value[:2] != '="' or value[-1:] != '"':
        raise ValueError("Missing quoting", value)

    cleaned = value[2:-1]
    if '"' in cleaned:
        raise NotImplementedError("Unexpected character", value)

    return cleaned


def _clean_result_row(row: dict) -> dict[str, str]:
    return {
        _clean_result_value(key): _clean_result_value(value)
        for key, value in row.items()
    }


class WinType(enum.Enum):
    DECISION = "DEC"
    MAJOR_DECISION = "MD"
    TECH_FALL = "TF"
    FALL = "F"
    FORFEIT = "FOR"
    MEDICAL_FORFEIT = "M FOR"
    MEDICAL_FORFEIT_FOR_LESS = "MFFL"
    DEFAULT = "DEF"
    DISQUALIFICATION = "DQ"
    BYE = "BYE"
    NO_CONTEST = "NC"

    @classmethod
    def ignored_types(cls) -> frozenset[WinType]:
        return frozenset(
            [
                cls.FORFEIT,
                cls.MEDICAL_FORFEIT,
                cls.MEDICAL_FORFEIT_FOR_LESS,
                cls.DEFAULT,
                cls.DISQUALIFICATION,
                cls.BYE,
                cls.NO_CONTEST,
            ]
        )

    def normalize(self) -> bracket_util.WinType:
        if self == WinType.DECISION:
            return bracket_util.WinType.DECISION

        if self == WinType.MAJOR_DECISION:
            return bracket_util.WinType.MAJOR_DECISION

        if self == WinType.TECH_FALL:
            return bracket_util.WinType.TECH_FALL

        if self == WinType.FALL:
            return bracket_util.WinType.FALL

        raise NotImplementedError("Unsupported win type", self)


_IGNORED_WIN_TYPES = WinType.ignored_types()


class CSVResult(_ForbidExtra):
    date: str = pydantic.Field(alias="Date")
    weight: str = pydantic.Field(alias="Weight")
    round: str = pydantic.Field(alias="Round")
    winning_wrestler: str = pydantic.Field(alias="Winning Wrestler")
    winning_team: str = pydantic.Field(alias="Winning Team")
    result: str = pydantic.Field(alias="Result")
    win_type: WinType = pydantic.Field(alias="Win Type")
    losing_wrestler: str = pydantic.Field(alias="Losing Wrestler")
    losing_team: str = pydantic.Field(alias="Losing Team")
    city: str = pydantic.Field(alias="City")
    state: str = pydantic.Field(alias="State")
    event: str = pydantic.Field(alias="Event")


def load_results_csv(event_id: str) -> list[CSVResult]:
    filename = _HERE / "_raw-data" / "flowrestling" / f"{event_id}.csv"
    with open(filename) as file_obj:
        reader = csv.DictReader(file_obj)
        rows = list(reader)

    result_rows: list[CSVResult] = []
    for row in rows:
        cleaned_row = _clean_result_row(row)
        result_row = CSVResult.model_validate(cleaned_row)
        result_rows.append(result_row)

    return result_rows


def _get_division_from_csv(
    csv_result: CSVResult, participant_map: dict[str, list[Participant]]
) -> tuple[str, str, str] | None:
    if csv_result.win_type in _IGNORED_WIN_TYPES:
        return None

    winner_key = bracket_util.get_participant_key(
        full_name=csv_result.winning_wrestler.strip(),
        team_name=csv_result.winning_team.strip(),
    )
    loser_key = bracket_util.get_participant_key(
        full_name=csv_result.losing_wrestler.strip(),
        team_name=csv_result.losing_team.strip(),
    )

    if loser_key == _EMPTY_LOSER_KEY:
        return None

    winner = participant_map.get(winner_key)
    loser = participant_map.get(loser_key)

    if winner is None:
        raise KeyError("Missing winner", winner_key)
    if loser is None:
        raise KeyError("Missing loser", loser_key)

    winner_divisions = [participant.division for participant in winner]
    loser_divisions = [participant.division for participant in loser]

    if len(winner_divisions) == 1:
        (winner_division,) = winner_divisions
        if len(loser_divisions) == 1:
            (loser_division,) = loser_divisions
            if winner_division == loser_division:
                return winner_key, loser_key, winner_division

            raise ValueError(
                "Winner and loser division mismatch", winner_division, loser_division
            )
        else:
            if winner_division in loser_divisions:
                return winner_key, loser_key, winner_division

            raise ValueError(
                "Winner and loser division mismatch", winner_division, loser_divisions
            )
    else:
        if len(loser_divisions) == 1:
            (loser_division,) = loser_divisions
            if loser_division in winner_divisions:
                return winner_key, loser_key, loser_division

            raise ValueError(
                "Winner and loser division mismatch", winner_divisions, loser_division
            )
        else:
            raise NotImplementedError(
                "Have not yet handled multiple wrestlers cross-bracketed"
            )


def _normalize_division_part(part: str) -> str:
    if part == "tots":
        return "tot"

    if part == "6u":
        return "tot"

    if part == "6&u":
        return "tot"

    if part == "5&6":
        return "tot"

    if part == "bantams":
        return "bantam"

    if part == "8u":
        return "bantam"

    if part == "7&8":
        return "bantam"

    if part == "intermediates":
        return "intermediate"

    if part == "10u":
        return "intermediate"

    if part == "9&10":
        return "intermediate"

    if part == "12u":
        return "novice"

    if part == "11&12":
        return "novice"

    if part == "seniors":
        return "senior"

    if part == "14u":
        return "senior"

    if part == "13&14":
        return "senior"

    if part in ("ikwf", "open"):
        return ""

    if part == "gilrs":
        return "girls"

    return part


def _normalize_division(division_str: str) -> bracket_util.Division:
    normalized = division_str.lower()

    normalized = normalized.replace("6 & under", "tot")
    normalized = normalized.replace("6 and under", "tot")
    normalized = normalized.replace("6 & younger", "tot")
    normalized = normalized.replace("6, 7, 8", "bantam")
    normalized = normalized.replace("6/7/8", "bantam")
    normalized = normalized.replace("7-8 year olds", "bantam")
    normalized = normalized.replace("6, 7, & 8", "bantam")
    normalized = normalized.replace("6,7, & 8", "bantam")
    normalized = normalized.replace("8, 9, 10", "intermediate")
    normalized = normalized.replace("8/9/10", "intermediate")
    normalized = normalized.replace("9-10 year olds", "intermediate")
    normalized = normalized.replace("8, 9, & 10", "intermediate")
    normalized = normalized.replace("10, 11, 12", "novice")
    normalized = normalized.replace("10/11/12", "novice")
    normalized = normalized.replace("10,11, & 12", "novice")
    normalized = normalized.replace("11-12 year olds", "novice")
    normalized = normalized.replace("10,11, &12", "novice")
    normalized = normalized.replace("12, 13, 14", "senior")
    normalized = normalized.replace("12/13/14", "senior")
    normalized = normalized.replace("13-14 year olds", "senior")
    normalized = normalized.replace("12,13 & 14", "senior")
    normalized = normalized.replace("12, 13, & 14", "senior")

    normalized = normalized.replace("-", " ")
    normalized = normalized.replace("(", " ")
    normalized = normalized.replace(")", " ")
    normalized = normalized.replace("/", " ")
    normalized = normalized.replace(":", " ")

    parts: list[str] = []
    for part in normalized.split():
        normalized_part = _normalize_division_part(part)
        if normalized_part == "":
            continue
        if normalized_part in parts:
            continue
        parts.append(normalized_part)

    parts.sort()
    normalized = " ".join(parts)

    if normalized in ("tot", "boys tot"):
        return bracket_util.Division.TOT

    if normalized in ("bantam", "bantam rookie", "bantam boys"):
        return bracket_util.Division.BANTAM

    if normalized in ("intermediate", "boys intermediate", "intermediate rookie"):
        return bracket_util.Division.INTERMEDIATE

    if normalized in ("novice", "boys novice"):
        return bracket_util.Division.NOVICE

    if normalized in ("senior", "boys senior", "boys novice senior"):
        return bracket_util.Division.SENIOR

    if normalized == "girls tot":
        return bracket_util.Division.GIRLS_TOT

    if normalized == "bantam girls":
        return bracket_util.Division.GIRLS_BANTAM

    if normalized == "girls intermediate":
        return bracket_util.Division.GIRLS_INTERMEDIATE

    if normalized == "girls novice":
        return bracket_util.Division.GIRLS_NOVICE

    if normalized in ("girls senior", "girls novice senior"):
        return bracket_util.Division.GIRLS_SENIOR

    raise NotImplementedError("Unknown division", normalized, division_str)


def map_csv_result(
    csv_result: CSVResult,
    participant_map: dict[str, list[Participant]],
    *,
    custom_division_mapping: dict[tuple[str, str | None], bracket_util.Division],
) -> bracket_util.Result | None:
    division_tuple = _get_division_from_csv(csv_result, participant_map)
    if division_tuple is None:
        return division_tuple

    winning_participant, losing_participant, division_str = division_tuple
    division = custom_division_mapping.get((division_str, None))
    if division is None:
        division = custom_division_mapping.get((division_str, csv_result.weight))
    if division is None:
        division = _normalize_division(division_str)

    return bracket_util.Result(
        weight=csv_result.weight,
        round=csv_result.round,
        division_str=division_str,
        division=division,
        winning_participant=winning_participant,
        losing_participant=losing_participant,
        result=csv_result.result,
        win_type=csv_result.win_type.normalize(),
    )
