import csv
import datetime
import functools
import pathlib

import pydantic

import bracket_util

_HERE = pathlib.Path(__file__).resolve().parent
_ROOT = _HERE.parent.parent


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


_InfractionKey = tuple[str, str, str, str, str, str, str, str, str]


class _Infraction(_ForbidExtra):
    infraction_type: str = pydantic.Field(alias="Infraction Type")
    ikwf_name: str = pydantic.Field(alias="IKWF Name")
    usaw_number: str = pydantic.Field(alias="USAW Number")
    ikwf_team_name: str = pydantic.Field(alias="IKWF Team Name")
    division: str = pydantic.Field(alias="Division")
    ikwf_age: int = pydantic.Field(alias="IKWF Age")
    event_id: str = pydantic.Field(alias="Event ID")
    event_name: str = pydantic.Field(alias="Event Name")
    event_date: datetime.date = pydantic.Field(alias="Event Date")

    def as_tuple(self) -> _InfractionKey:
        return (
            self.infraction_type,
            self.ikwf_name,
            self.usaw_number,
            self.ikwf_team_name,
            self.division,
            str(self.ikwf_age),
            self.event_id,
            self.event_name,
            str(self.event_date),
        )


@functools.cache
def _ages_for_division(division: bracket_util.Division) -> frozenset[int]:
    if division in (bracket_util.Division.TOT, bracket_util.Division.GIRLS_TOT):
        return frozenset([4, 5, 6])

    if division in (bracket_util.Division.BANTAM, bracket_util.Division.GIRLS_BANTAM):
        return frozenset([6, 7, 8])

    if division in (
        bracket_util.Division.INTERMEDIATE,
        bracket_util.Division.GIRLS_INTERMEDIATE,
    ):
        return frozenset([8, 9, 10])

    if division in (bracket_util.Division.NOVICE, bracket_util.Division.GIRLS_NOVICE):
        return frozenset([10, 11, 12])

    if division in (bracket_util.Division.SENIOR, bracket_util.Division.GIRLS_SENIOR):
        return frozenset([12, 13, 14])

    raise NotImplementedError("Unsupported division", division)


@functools.cache
def _display_for_division(division: bracket_util.Division) -> str:
    if division == bracket_util.Division.TOT:
        return "Tot"

    if division == bracket_util.Division.BANTAM:
        return "Bantam"

    if division == bracket_util.Division.INTERMEDIATE:
        return "Intermediate"

    if division == bracket_util.Division.NOVICE:
        return "Novice"

    if division == bracket_util.Division.SENIOR:
        return "Senior"

    if division == bracket_util.Division.GIRLS_TOT:
        return "Girls Tot"

    if division == bracket_util.Division.GIRLS_BANTAM:
        return "Girls Bantam"

    if division == bracket_util.Division.GIRLS_INTERMEDIATE:
        return "Girls Intermediate"

    if division == bracket_util.Division.GIRLS_NOVICE:
        return "Girls Novice"

    if division == bracket_util.Division.GIRLS_SENIOR:
        return "Girls Senior"

    if division == bracket_util.Division.GIRLS_OPEN:
        return "Girls Open"

    raise NotImplementedError("Unsupported division", division)


def _determine_infraction_type(
    division: bracket_util.Division, ikwf_age: int | None
) -> str | None:
    if ikwf_age is None:
        return None

    if division == bracket_util.Division.GIRLS_OPEN:
        return None

    allowed_ages = _ages_for_division(division)
    if ikwf_age in allowed_ages:
        return None

    if ikwf_age < min(allowed_ages):
        return "Wrestled up"

    if ikwf_age > max(allowed_ages):
        return "Invalid age"

    raise NotImplementedError("Unexpected value", ikwf_age, division, allowed_ages)


def _add_infraction(
    infractions: dict[_InfractionKey, _Infraction], infraction: _Infraction
) -> None:
    key = infraction.as_tuple()
    infractions[key] = infraction


def _validate_athletes(
    joined_result: bracket_util.JoinedResult,
    infractions: dict[_InfractionKey, _Infraction],
) -> None:
    division = joined_result.division
    division_text = _display_for_division(division)

    event_id = joined_result.event_id
    event_name = joined_result.event_name
    event_date = joined_result.event_date

    winner_infraction_type = _determine_infraction_type(
        division, joined_result.winner_ikwf_age
    )
    if winner_infraction_type is not None:
        _add_infraction(
            infractions,
            _Infraction(
                infraction_type=winner_infraction_type,
                ikwf_name=joined_result.winner_ikwf_name,
                usaw_number=joined_result.winner_usaw_number,
                ikwf_team_name=joined_result.winner_team_name,
                division=division_text,
                ikwf_age=joined_result.winner_ikwf_age,
                event_id=event_id,
                event_name=event_name,
                event_date=event_date,
            ),
        )

    loser_infraction_type = _determine_infraction_type(
        division, joined_result.loser_ikwf_age
    )
    if loser_infraction_type is not None:
        _add_infraction(
            infractions,
            _Infraction(
                infraction_type=loser_infraction_type,
                ikwf_name=joined_result.loser_ikwf_name,
                usaw_number=joined_result.loser_usaw_number,
                ikwf_team_name=joined_result.loser_team_name,
                division=division_text,
                ikwf_age=joined_result.loser_ikwf_age,
                event_id=event_id,
                event_name=event_name,
                event_date=event_date,
            ),
        )


def _sort_func(infraction: _Infraction) -> tuple[int, str, datetime.date]:
    return infraction.ikwf_age, infraction.usaw_number, infraction.event_date


class _Infractions(pydantic.RootModel[list[_Infraction]]):
    pass


def _save_infractions(infractions: dict[_InfractionKey, _Infraction]) -> None:
    if not infractions:
        raise NotImplementedError("No infractions found")

    infractions_list = sorted(infractions.values(), key=_sort_func)
    as_root = _Infractions(root=infractions_list)
    as_python = as_root.model_dump(mode="json", by_alias=True)

    column_names = list(as_python[0].keys())

    filename = _ROOT / "_parsed-data" / "age-infractions.csv"
    with open(filename, "w") as file_obj:
        writer = csv.DictWriter(file_obj, fieldnames=column_names)
        writer.writeheader()
        writer.writerows(as_python)


def main() -> None:
    joined_results = bracket_util.load_joined_results()
    infractions: dict[_InfractionKey, _Infraction] = {}
    for joined_result in joined_results:
        _validate_athletes(joined_result, infractions)

    _save_infractions(infractions)


if __name__ == "__main__":
    main()
