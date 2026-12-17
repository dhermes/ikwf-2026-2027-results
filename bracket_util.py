import enum
import pathlib

import pydantic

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
    weight: float | None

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
    GIRLS_OPEN = "girls_open"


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
    validated = _MappedResults(root=results)
    as_json = validated.model_dump_json(indent=2)

    filename = _HERE / "_parsed-data" / "event-matches.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")
