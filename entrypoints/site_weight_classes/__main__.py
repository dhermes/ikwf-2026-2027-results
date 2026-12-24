import decimal
import pathlib

import pydantic

import bracket_util
import club_util
import record_util
import weight_util

_HERE = pathlib.Path(__file__).resolve().parent
_ROOT = _HERE.parent.parent


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class _AthleteInfo(_ForbidExtra):
    name: str
    club_name: str
    sectional: club_util.Sectional


def _get_usaw_roster_map() -> dict[str, _AthleteInfo]:
    rosters = club_util.load_rosters()
    athlete_infos: dict[str, _AthleteInfo] = {}
    for club_info in rosters:
        for athlete in club_info.athletes:
            usaw_number = athlete.usaw_number
            if usaw_number in athlete_infos:
                raise KeyError("Duplicate athlete", usaw_number)

            athlete_infos[usaw_number] = _AthleteInfo(
                name=athlete.name,
                club_name=club_info.club_name,
                sectional=club_info.sectional,
            )

    return athlete_infos


class _AthleteWinLoss(_ForbidExtra):
    name: str
    club_name: str
    ikwf_age: int
    projected_weight: decimal.Decimal
    records: record_util.Records
    record_weighted_score: decimal.Decimal
    previous_year_result: str | None


_SectionalMap = dict[club_util.Sectional, list[_AthleteWinLoss]]
_WeightMap = dict[int, _SectionalMap]
_WeightClassMap = dict[bracket_util.Division, _WeightMap]


class _RootWeightClassMap(pydantic.RootModel[_WeightClassMap]):
    pass


def _athlete_key(athlete: _AthleteWinLoss) -> tuple[decimal.Decimal, str]:
    record_weighted_score = athlete.record_weighted_score
    return -record_weighted_score, athlete.name


def _sort_athletes(athletes: list[_AthleteWinLoss]) -> list[_AthleteWinLoss]:
    return sorted(athletes, key=_athlete_key)


def _sectional_key(sectional: club_util.Sectional) -> str:
    return sectional.value


def _sort_sectional_map(sectional_map: _SectionalMap) -> _SectionalMap:
    sorted_keys = sorted(sectional_map.keys(), key=_sectional_key)
    sorted_output = {key: _sort_athletes(sectional_map[key]) for key in sorted_keys}
    return sorted_output


def _sort_weight_map(weight_map: _WeightMap) -> _WeightMap:
    sorted_weights = sorted(weight_map.keys())
    return {key: _sort_sectional_map(weight_map[key]) for key in sorted_weights}


def _division_key(division: bracket_util.Division) -> str:
    return division.value


def _save_all_weights(weight_class_map: _WeightClassMap) -> None:
    sorted_keys = sorted(weight_class_map.keys(), key=_division_key)
    sorted_output = {
        key: _sort_weight_map(weight_class_map[key]) for key in sorted_keys
    }

    as_root = _RootWeightClassMap(root=sorted_output)
    as_json = as_root.model_dump_json(indent=2)

    filename = _ROOT / "_parsed-data" / "classes-for-site.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


def _display_previous_year_result(
    usaw_number: str, previous_year_results: dict[str, record_util.PreviousYearResult]
) -> str | None:
    result_info = previous_year_results.get(usaw_number)
    if result_info is None:
        return None

    division_str = bracket_util.division_display(result_info.division)
    bracket_str = f"{division_str} {result_info.weight}"

    if result_info.placement_state == "":
        if result_info.placement_sectional == "1st":
            return f"Sectional Champion, {bracket_str}"

        return f"State Qualifier, {bracket_str}"

    if result_info.placement_state == "1st":
        return f"State Champion, {bracket_str}"

    if result_info.placement_state == "2nd":
        return f"State Finalist (2nd), {bracket_str}"

    return f"State Placer ({result_info.placement_state}), {bracket_str}"


def main() -> None:
    usaw_roster_map = _get_usaw_roster_map()
    record_by_usaw = record_util.load_records()
    wrestler_info_by_usaw = weight_util.load_wrestler_info()
    previous_year_results = record_util.load_previous_year_results()

    weight_class_map: _WeightClassMap = {}
    for usaw_number, wrestler_info in wrestler_info_by_usaw.items():
        records = record_by_usaw[usaw_number]
        athlete_info = usaw_roster_map[usaw_number]
        sectional = athlete_info.sectional
        previous_year_result = _display_previous_year_result(
            usaw_number, previous_year_results
        )

        for projected_weight_class in wrestler_info.projected_weight_classes:
            division = projected_weight_class.division
            if division not in weight_class_map:
                weight_class_map[division] = {}

            within_division = weight_class_map[division]
            weight = projected_weight_class.weight
            if weight not in within_division:
                within_division[weight] = {}

            within_weight = within_division[weight]
            if sectional not in within_weight:
                within_weight[sectional] = []

            within_sectional_weight = within_weight[sectional]
            record_weighted_score = record_util.get_record_weighted_score(
                division, records
            )
            within_sectional_weight.append(
                _AthleteWinLoss(
                    name=athlete_info.name,
                    club_name=athlete_info.club_name,
                    ikwf_age=wrestler_info.ikwf_age,
                    projected_weight=wrestler_info.projected_weight,
                    records=records,
                    record_weighted_score=record_weighted_score,
                    previous_year_result=previous_year_result,
                )
            )

    _save_all_weights(weight_class_map)


if __name__ == "__main__":
    main()
