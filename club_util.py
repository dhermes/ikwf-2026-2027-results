import decimal
import enum
import json
import pathlib

import pydantic

_HERE = pathlib.Path(__file__).resolve().parent


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class Athlete(_ForbidExtra):
    usaw_number: str
    name: str
    ikwf_age: int


class Sectional(enum.Enum):
    CENTRAL = "Central"
    NORTH = "North"
    SOUTH = "South"
    WEST = "West"
    CENTRAL_CHICAGO = "Central Chicago"
    NORTH_CHICAGO = "North Chicago"
    SOUTH_CHICAGO = "South Chicago"
    WEST_CHICAGO = "West Chicago"


class ClubInfo(_ForbidExtra):
    club_name: str
    sectional: Sectional
    athletes: list[Athlete]


class _Clubs(pydantic.RootModel[list[ClubInfo]]):
    pass


def load_rosters() -> list[ClubInfo]:
    filename = _HERE / "_parsed-data" / "rosters.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _Clubs.model_validate_json(as_json)
    return validated.root


class AthleteInfo(_ForbidExtra):
    name: str
    club_name: str
    sectional: Sectional


def get_usaw_roster_map() -> dict[str, AthleteInfo]:
    rosters = load_rosters()
    athlete_infos: dict[str, AthleteInfo] = {}
    for club_info in rosters:
        for athlete in club_info.athletes:
            usaw_number = athlete.usaw_number
            if usaw_number in athlete_infos:
                raise KeyError("Duplicate athlete", usaw_number)

            athlete_infos[usaw_number] = AthleteInfo(
                name=athlete.name,
                club_name=club_info.club_name,
                sectional=club_info.sectional,
            )

    return athlete_infos


def save_rosters(rosters: list[ClubInfo]) -> None:
    validated = _Clubs(root=rosters)
    as_json = validated.model_dump_json(indent=2)

    filename = _HERE / "_parsed-data" / "rosters.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


class MappedTeam(_ForbidExtra):
    event_team_name: str
    club_name: str | None
    unmatched_reason: str | None

    def match_needed(self) -> bool:
        return self.club_name is None and self.unmatched_reason is None


class _MappedTeams(pydantic.RootModel[dict[str, dict[str, MappedTeam]]]):
    pass


def load_mapped_teams() -> dict[str, dict[str, MappedTeam]]:
    filename = _HERE / "_parsed-data" / "event-teams.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _MappedTeams.model_validate_json(as_json)
    return validated.root


def save_mapped_teams(mapped_teams: dict[str, dict[str, MappedTeam]]) -> None:
    validated = _MappedTeams(root=mapped_teams)
    as_json = validated.model_dump_json(indent=2)

    filename = _HERE / "_parsed-data" / "event-teams.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


class _IntList(pydantic.RootModel[list[int]]):
    pass


def load_club_ids() -> list[int]:
    filename = _HERE / "_parsed-data" / "club-ids.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _IntList.model_validate_json(as_json)
    return validated.root


def save_club_ids(club_ids: list[int]) -> None:
    club_ids = sorted(club_ids)

    filename = _HERE / "_parsed-data" / "club-ids.json"
    as_json = json.dumps(club_ids, indent=4)
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


class ClubAthlete(Athlete):
    club_name: str
    sectional: Sectional

    @classmethod
    def from_athlete(cls, club_info: ClubInfo, athlete: Athlete) -> ClubAthlete:
        return cls(
            usaw_number=athlete.usaw_number,
            name=athlete.name,
            ikwf_age=athlete.ikwf_age,
            club_name=club_info.club_name,
            sectional=club_info.sectional,
        )


class MappedAthlete(_ForbidExtra):
    event_athlete_name: str
    event_team_name: str
    club_name: str | None
    weight: decimal.Decimal | None
    athlete: ClubAthlete | None
    unmatched_reason: str | None

    def match_needed(self) -> bool:
        return self.athlete is None and self.unmatched_reason is None


class _MappedAthletes(pydantic.RootModel[dict[str, dict[str, MappedAthlete]]]):
    pass


def load_mapped_athletes() -> dict[str, dict[str, MappedAthlete]]:
    filename = _HERE / "_parsed-data" / "event-athletes.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _MappedAthletes.model_validate_json(as_json)
    return validated.root


def _sort_by_keys[T](value: dict[str, T]) -> dict[str, T]:
    sorted_keys = sorted(value.keys())
    return {key: value[key] for key in sorted_keys}


def save_mapped_athletes(mapped_athletes: dict[str, dict[str, MappedAthlete]]) -> None:
    validated = _MappedAthletes(root=mapped_athletes)
    as_python = validated.model_dump(mode="json")

    sorted_keys = sorted(as_python.keys())
    to_store = {key: _sort_by_keys(as_python[key]) for key in sorted_keys}

    filename = _HERE / "_parsed-data" / "event-athletes.json"
    with open(filename, "w") as file_obj:
        json.dump(to_store, file_obj, indent=2)
        file_obj.write("\n")


class Gender(enum.Enum):
    MALE = "Male"
    FEMALE = "Female"


class _MaleFemaleMap(pydantic.RootModel[dict[str, Gender]]):
    pass


def load_male_female() -> dict[str, Gender]:
    filename = _HERE / "_parsed-data" / "male-female.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _MaleFemaleMap.model_validate_json(as_json)
    return validated.root
