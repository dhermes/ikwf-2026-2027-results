import datetime
import decimal
import enum
import pathlib

import pydantic

import club_util

_HERE = pathlib.Path(__file__).resolve().parent


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


AthleteWeightKey = tuple[str, str, str]


class AthleteWeight(_ForbidExtra):
    name: str
    group: str
    team: str
    team_state: str | None
    weight: decimal.Decimal | None

    def to_key(self) -> AthleteWeightKey:
        return self.name, self.group, self.team


def get_participant_key(*, full_name: str, team_name: str) -> str:
    return f"{full_name}::{team_name}"


class Division(enum.Enum):
    TOT = "tot"
    BANTAM = "bantam"
    INTERMEDIATE = "intermediate"
    NOVICE = "novice"
    SENIOR = "senior"
    GIRLS_TOT = "girls_tot"
    GIRLS_BANTAM = "girls_bantam"
    GIRLS_INTERMEDIATE = "girls_intermediate"
    GIRLS_NOVICE = "girls_novice"
    GIRLS_SENIOR = "girls_senior"


def division_display(division: Division) -> str:
    if division == Division.BANTAM:
        return "Bantam"

    if division == Division.INTERMEDIATE:
        return "Intermediate"

    if division == Division.NOVICE:
        return "Novice"

    if division == Division.SENIOR:
        return "Senior"

    if division == Division.GIRLS_BANTAM:
        return "Girls Bantam"

    if division == Division.GIRLS_INTERMEDIATE:
        return "Girls Intermediate"

    if division == Division.GIRLS_NOVICE:
        return "Girls Novice"

    if division == Division.GIRLS_SENIOR:
        return "Girls Senior"

    raise NotImplementedError("Unknown division", division)


def division_index(division: Division) -> int:
    if division == Division.BANTAM:
        return 1

    if division == Division.INTERMEDIATE:
        return 2

    if division == Division.NOVICE:
        return 3

    if division == Division.SENIOR:
        return 4

    if division == Division.GIRLS_BANTAM:
        return 5

    if division == Division.GIRLS_INTERMEDIATE:
        return 6

    if division == Division.GIRLS_NOVICE:
        return 7

    if division == Division.GIRLS_SENIOR:
        return 8

    raise NotImplementedError("Unknown division", division)


class WinType(enum.Enum):
    DECISION = "decision"
    MAJOR_DECISION = "major_decision"
    TECH_FALL = "tech_fall"
    FALL = "fall"


class Result(_ForbidExtra):
    weight: str
    round: str
    division_str: str
    division: Division
    winning_participant: str
    losing_participant: str
    result: str
    win_type: WinType


class _MappedResults(pydantic.RootModel[dict[str, list[Result]]]):
    pass


def load_mapped_results() -> dict[str, list[Result]]:
    filename = _HERE / "_parsed-data" / "event-matches.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _MappedResults.model_validate_json(as_json)
    return validated.root


def save_mapped_results(results: dict[str, list[Result]]) -> None:
    keys = sorted(results.keys())
    as_sorted = {key: results[key] for key in keys}
    validated = _MappedResults(root=as_sorted)
    as_json = validated.model_dump_json(indent=2)

    filename = _HERE / "_parsed-data" / "event-matches.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


class JoinedResult(_ForbidExtra):
    event_id: str
    event_date: datetime.date
    event_name: str
    weight: str
    round: str
    division_str: str
    division: Division
    winner_name: str
    winner_team_name: str
    winner_weight: decimal.Decimal | None
    winner_ikwf_name: str | None
    winner_ikwf_team_name: str | None
    winner_usaw_number: str | None
    winner_ikwf_age: int | None
    winner_note: str | None
    winner_sectional: club_util.Sectional | None
    loser_name: str
    loser_team_name: str
    loser_weight: decimal.Decimal | None
    loser_ikwf_name: str | None
    loser_ikwf_team_name: str | None
    loser_usaw_number: str | None
    loser_ikwf_age: int | None
    loser_note: str | None
    loser_sectional: club_util.Sectional | None
    result: str
    win_type: WinType

    @classmethod
    def from_result(
        cls,
        event_id: str,
        event_date: datetime.date,
        event_name: str,
        result: Result,
        event_mapped_athletes: dict[str, club_util.MappedAthlete],
    ) -> JoinedResult:
        winner = event_mapped_athletes.get(result.winning_participant)
        loser = event_mapped_athletes.get(result.losing_participant)

        if winner is None:
            raise KeyError("Missing participant", result.winning_participant)
        if loser is None:
            raise KeyError("Missing participant", result.losing_participant)

        winner_ikwf_name = None
        winner_ikwf_team_name = None
        winner_usaw_number = None
        winner_ikwf_age = None
        winner_sectional = None
        if winner.athlete is not None:
            winner_ikwf_name = winner.athlete.name
            winner_ikwf_team_name = winner.athlete.club_name
            winner_usaw_number = winner.athlete.usaw_number
            winner_ikwf_age = winner.athlete.ikwf_age
            winner_sectional = winner.athlete.sectional

        loser_ikwf_name = None
        loser_ikwf_team_name = None
        loser_usaw_number = None
        loser_ikwf_age = None
        loser_sectional = None
        if loser.athlete is not None:
            loser_ikwf_name = loser.athlete.name
            loser_ikwf_team_name = loser.athlete.club_name
            loser_usaw_number = loser.athlete.usaw_number
            loser_ikwf_age = loser.athlete.ikwf_age
            loser_sectional = loser.athlete.sectional

        loser_usaw_number = None
        if loser.athlete is not None:
            loser_usaw_number = loser.athlete.usaw_number

        return cls(
            event_id=event_id,
            event_date=event_date,
            event_name=event_name,
            weight=result.weight,
            round=result.round,
            division_str=result.division_str,
            division=result.division,
            winner_name=winner.event_athlete_name,
            winner_team_name=winner.event_team_name,
            winner_weight=winner.weight,
            winner_ikwf_name=winner_ikwf_name,
            winner_ikwf_team_name=winner_ikwf_team_name,
            winner_usaw_number=winner_usaw_number,
            winner_ikwf_age=winner_ikwf_age,
            winner_note=winner.unmatched_reason,
            winner_sectional=winner_sectional,
            loser_name=loser.event_athlete_name,
            loser_team_name=loser.event_team_name,
            loser_weight=loser.weight,
            loser_ikwf_name=loser_ikwf_name,
            loser_ikwf_team_name=loser_ikwf_team_name,
            loser_usaw_number=loser_usaw_number,
            loser_ikwf_age=loser_ikwf_age,
            loser_note=loser.unmatched_reason,
            loser_sectional=loser_sectional,
            result=result.result,
            win_type=result.win_type,
        )


class _JoinedResults(pydantic.RootModel[list[JoinedResult]]):
    pass


def save_joined_results(joined_results: list[JoinedResult]) -> None:
    validated = _JoinedResults(root=joined_results)
    as_json = validated.model_dump_json(indent=2)

    filename = _HERE / "_parsed-data" / "all-results.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


def load_joined_results() -> list[JoinedResult]:
    filename = _HERE / "_parsed-data" / "all-results.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _JoinedResults.model_validate_json(as_json)
    return validated.root
