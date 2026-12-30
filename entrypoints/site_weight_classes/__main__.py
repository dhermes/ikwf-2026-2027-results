import decimal
import pathlib

import pydantic

import bracket_util
import club_util
import record_util
import weight_util

_HERE = pathlib.Path(__file__).resolve().parent
_ROOT = _HERE.parent.parent
_QUANTIZE_TENTH = decimal.Decimal("0.1")
_DIVISIONS_ORDERED = (
    bracket_util.Division.BANTAM,
    bracket_util.Division.GIRLS_BANTAM,
    bracket_util.Division.INTERMEDIATE,
    bracket_util.Division.GIRLS_INTERMEDIATE,
    bracket_util.Division.NOVICE,
    bracket_util.Division.GIRLS_NOVICE,
    bracket_util.Division.SENIOR,
    bracket_util.Division.GIRLS_SENIOR,
)
_WEIGHT_TOO_LOW_FRACTION = decimal.Decimal("0.8")


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class _DivisionWinLoss(_ForbidExtra):
    division: str
    record: str
    decision_count: int
    major_decision_count: int
    tech_fall_count: int
    fall_count: int


class _WeightClassEntry(_ForbidExtra):
    name: str
    usaw_number: str
    club_name: str
    ikwf_age: int
    sectional: club_util.Sectional
    projected_weight: decimal.Decimal
    weigh_ins: list[weight_util.WeighIn]
    primary: bool
    win: int
    loss: int
    age_below_division: bool
    weight_threshold: int
    winloss_by_division: list[_DivisionWinLoss]
    record_weighted_score: decimal.Decimal
    previous_year_result: str | None


class _WeightClass(_ForbidExtra):
    weight: int
    primary_count: int
    primary_bar_width: decimal.Decimal
    eligible_count: int
    athletes: list[_WeightClassEntry]


_WeightMap = dict[int, _WeightClass]
_WeightClassMap = dict[bracket_util.Division, _WeightMap]


def _entry_key(entry: _WeightClassEntry) -> tuple[decimal.Decimal, str]:
    record_weighted_score = entry.record_weighted_score
    return -record_weighted_score, entry.name


class _WeightClassSummary(_ForbidExtra):
    division: str
    division_slug: str
    weight_classes: list[_WeightClass]


class _WeightClassSummaries(pydantic.RootModel[list[_WeightClassSummary]]):
    pass


def _save_all_weights(weight_class_summaries: list[_WeightClassSummary]) -> None:
    as_root = _WeightClassSummaries(root=weight_class_summaries)
    as_json = as_root.model_dump_json(indent=2)

    filename = _ROOT / "_parsed-data" / "classes-for-site.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


def _sort_division_win_loss(division_win_loss: _DivisionWinLoss) -> int:
    division = division_win_loss.division
    if division == "Overall":
        return 0
    if division == "Senior":
        return 1
    if division == "Girls Senior":
        return 2
    if division == "Girls Open":
        return 3
    if division == "Novice":
        return 4
    if division == "Girls Novice":
        return 5
    if division == "Intermediate":
        return 6
    if division == "Girls Intermediate":
        return 7
    if division == "Bantam":
        return 8
    if division == "Girls Bantam":
        return 9
    if division == "Tot":
        return 10
    if division == "Girls Tot":
        return 11

    raise NotImplementedError("Unknown division", division)


def _extended_division_display(division: bracket_util.Division) -> str:
    if division == bracket_util.Division.GIRLS_TOT:
        return "Girls Tot"

    if division == bracket_util.Division.TOT:
        return "Tot"

    return bracket_util.division_display(division)


def _get_division_slug(division: bracket_util.Division) -> str:
    if division == bracket_util.Division.BANTAM:
        return "bantam"

    if division == bracket_util.Division.INTERMEDIATE:
        return "intermediate"

    if division == bracket_util.Division.NOVICE:
        return "novice"

    if division == bracket_util.Division.SENIOR:
        return "senior"

    if division == bracket_util.Division.GIRLS_BANTAM:
        return "bantam-girls"

    if division == bracket_util.Division.GIRLS_INTERMEDIATE:
        return "intermediate-girls"

    if division == bracket_util.Division.GIRLS_NOVICE:
        return "novice-girls"

    if division == bracket_util.Division.GIRLS_SENIOR:
        return "senior-girls"

    raise NotImplementedError("Unknown division", division)


def _get_winloss_by_division(records: record_util.Records) -> list[_DivisionWinLoss]:
    overall_decision_count = 0
    overall_major_decision_count = 0
    overall_tech_fall_count = 0
    overall_fall_count = 0

    all_divisions: list[_DivisionWinLoss] = []
    for division, division_record in records.by_division.items():
        division_str = _extended_division_display(division)

        overall_decision_count += division_record.decision_count
        overall_major_decision_count += division_record.major_decision_count
        overall_tech_fall_count += division_record.tech_fall_count
        overall_fall_count += division_record.fall_count

        all_divisions.append(
            _DivisionWinLoss(
                division=division_str,
                record=f"{division_record.win}-{division_record.loss}",
                decision_count=division_record.decision_count,
                major_decision_count=division_record.major_decision_count,
                tech_fall_count=division_record.tech_fall_count,
                fall_count=division_record.fall_count,
            )
        )

    all_divisions.append(
        _DivisionWinLoss(
            division="Overall",
            record=f"{records.win}-{records.loss}",
            decision_count=overall_decision_count,
            major_decision_count=overall_major_decision_count,
            tech_fall_count=overall_tech_fall_count,
            fall_count=overall_fall_count,
        )
    )

    all_divisions.sort(key=_sort_division_win_loss)
    return all_divisions


def _get_age_below_division(division: bracket_util.Division, ikwf_age: int) -> bool:
    if (
        division in (bracket_util.Division.SENIOR, bracket_util.Division.GIRLS_SENIOR)
        and ikwf_age < 13
    ):
        return True

    if (
        division in (bracket_util.Division.NOVICE, bracket_util.Division.GIRLS_NOVICE)
        and ikwf_age < 11
    ):
        return True

    if (
        division
        in (
            bracket_util.Division.INTERMEDIATE,
            bracket_util.Division.GIRLS_INTERMEDIATE,
        )
        and ikwf_age < 9
    ):
        return True

    return (
        division in (bracket_util.Division.BANTAM, bracket_util.Division.GIRLS_BANTAM)
        and ikwf_age < 7
    )


def _get_weight_threshold(weight: int, projected_weight: decimal.Decimal) -> int:
    if projected_weight > weight:
        return 1

    too_low = decimal.Decimal(weight) * _WEIGHT_TOO_LOW_FRACTION
    if projected_weight < too_low:
        return -1

    return 0


def _allow_tot_primary(weight_class_summaries: list[_WeightClassSummary]) -> None:
    """Allow final pass to allow some Tots to have a primary weight class.

    Conditional only if they wrestle in Bantam brackets.
    """
    bantam_divisions = frozenset(
        [
            bracket_util.division_display(bracket_util.Division.BANTAM),
            bracket_util.division_display(bracket_util.Division.GIRLS_BANTAM),
        ]
    )
    for weight_class_summary in weight_class_summaries:
        if weight_class_summary.division not in bantam_divisions:
            continue

        for weight_class in weight_class_summary.weight_classes:
            for entry in weight_class.athletes:
                if entry.ikwf_age >= 7:
                    continue

                if entry.projected_weight > weight_class.weight:
                    continue

                # Check if they have wrestled Bantam at any point
                has_wrestled_bantam = any(
                    division_win_loss.division in bantam_divisions
                    for division_win_loss in entry.winloss_by_division
                )
                if not has_wrestled_bantam:
                    continue

                # NOTE: This relies on the fact that a Tot can only have two
                #       weight classes and one of them they must already be
                #       under the weight limit.
                entry.primary = True

            # Re-compute the `primary_count` after updating the entries
            weight_class.primary_count = sum(
                1 for entry in weight_class.athletes if entry.primary
            )

        # Re-compute the `primary_bar_width` because each of the weight classes
        # primary counts may (will) have updated
        max_primary = max(
            weight_class.primary_count
            for weight_class in weight_class_summary.weight_classes
        )
        for weight_class in weight_class_summary.weight_classes:
            primary_bar_width = (100.0 * weight_class.primary_count) / max_primary
            weight_class.primary_bar_width = decimal.Decimal(
                primary_bar_width
            ).quantize(_QUANTIZE_TENTH)


def main() -> None:
    usaw_roster_map = club_util.get_usaw_roster_map()
    record_by_usaw = record_util.load_records()
    wrestler_info_by_usaw = weight_util.load_wrestler_info()
    previous_year_info = record_util.load_previous_year_info()

    weight_class_map: _WeightClassMap = {}
    for usaw_number, wrestler_info in wrestler_info_by_usaw.items():
        records = record_by_usaw[usaw_number]
        athlete_info = usaw_roster_map[usaw_number]
        sectional = athlete_info.sectional
        previous_year_result = previous_year_info.get(usaw_number)

        for projected_weight_class in wrestler_info.projected_weight_classes:
            division = projected_weight_class.division
            if division not in weight_class_map:
                weight_class_map[division] = {}

            within_division = weight_class_map[division]
            weight = projected_weight_class.weight
            if weight not in within_division:
                within_division[weight] = _WeightClass(
                    weight=weight,
                    primary_count=0,
                    primary_bar_width="100.0",
                    eligible_count=0,
                    athletes=[],
                )

            within_weight = within_division[weight]

            record_weighted_score = record_util.get_record_weighted_score(
                division, records
            )
            winloss_by_division = _get_winloss_by_division(records)
            within_weight.eligible_count += 1
            if projected_weight_class.primary:
                within_weight.primary_count += 1

            age_below_division = _get_age_below_division(
                division, wrestler_info.ikwf_age
            )
            weight_threshold = _get_weight_threshold(
                weight, wrestler_info.projected_weight
            )
            within_weight.athletes.append(
                _WeightClassEntry(
                    name=athlete_info.name,
                    usaw_number=usaw_number,
                    club_name=athlete_info.club_name,
                    ikwf_age=wrestler_info.ikwf_age,
                    sectional=sectional,
                    projected_weight=wrestler_info.projected_weight,
                    weigh_ins=wrestler_info.weigh_ins,
                    primary=projected_weight_class.primary,
                    win=records.win,
                    loss=records.loss,
                    age_below_division=age_below_division,
                    weight_threshold=weight_threshold,
                    winloss_by_division=winloss_by_division,
                    record_weighted_score=record_weighted_score,
                    previous_year_result=previous_year_result,
                )
            )

    for weight_map in weight_class_map.values():
        max_primary = max(
            weight_class.primary_count for weight_class in weight_map.values()
        )
        for weight_class in weight_map.values():
            primary_bar_width = (100.0 * weight_class.primary_count) / max_primary
            weight_class.primary_bar_width = decimal.Decimal(
                primary_bar_width
            ).quantize(_QUANTIZE_TENTH)

    # Convert into a list (in specific order) and ensure athletes are sorted
    # in every weight class

    weight_class_summaries: list[_WeightClassSummary] = []
    for division in _DIVISIONS_ORDERED:
        weights = weight_util.get_weight_classes(division)
        weight_map = weight_class_map.pop(division, None)
        if weight_map is None:
            raise NotImplementedError("Missing key invariant violation")

        weight_class_summary = _WeightClassSummary(
            division=bracket_util.division_display(division),
            division_slug=_get_division_slug(division),
            weight_classes=[],
        )
        weight_class_summaries.append(weight_class_summary)

        for weight in weights:
            weight_class = weight_map.pop(weight, None)
            if weight_class is None:
                raise ValueError("Missing weight class", division, weight)

            weight_class.athletes = sorted(weight_class.athletes, key=_entry_key)
            weight_class_summary.weight_classes.append(weight_class)

        if weight_map:
            raise ValueError("Not all weights were used", division)

    if weight_class_map:
        raise ValueError("Not all divisions were used")

    _allow_tot_primary(weight_class_summaries)

    _save_all_weights(weight_class_summaries)


if __name__ == "__main__":
    main()
