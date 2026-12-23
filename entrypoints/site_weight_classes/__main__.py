import decimal

import pydantic

import bracket_util
import club_util
import record_util
import weight_util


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


_WeightClassMap = dict[
    bracket_util.Division, dict[int, dict[club_util.Sectional, list[_AthleteWinLoss]]]
]


def main() -> None:
    usaw_roster_map = _get_usaw_roster_map()
    record_by_usaw = record_util.load_records()
    wrestler_info_by_usaw = weight_util.load_wrestler_info()

    weight_class_map: _WeightClassMap = {}
    for usaw_number, wrestler_info in wrestler_info_by_usaw.items():
        records = record_by_usaw[usaw_number]
        athlete_info = usaw_roster_map[usaw_number]
        sectional = athlete_info.sectional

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
            within_sectional_weight.append(
                _AthleteWinLoss(
                    name=athlete_info.name,
                    club_name=athlete_info.club_name,
                    ikwf_age=wrestler_info.ikwf_age,
                    projected_weight=wrestler_info.projected_weight,
                    records=records,
                )
            )


if __name__ == "__main__":
    main()
