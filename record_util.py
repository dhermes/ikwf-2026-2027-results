import decimal
import pathlib

import pydantic

import bracket_util

_HERE = pathlib.Path(__file__).resolve().parent


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class DivisionRecord(_ForbidExtra):
    win: int
    loss: int


class Records(_ForbidExtra):
    win: int
    loss: int
    winning_percentage: decimal.Decimal
    adjusted_percentage: decimal.Decimal
    record_weighted_score: decimal.Decimal
    by_division: dict[bracket_util.Division, DivisionRecord]


class _AllRecords(pydantic.RootModel[dict[str, Records]]):
    pass


def add_result(
    record_by_usaw: dict[str, Records],
    division: bracket_util.Division,
    usaw_number: str | None,
    *,
    win: bool,
) -> None:
    if usaw_number is None:
        return

    if usaw_number not in record_by_usaw:
        record_by_usaw[usaw_number] = Records(
            win=0,
            loss=0,
            winning_percentage="0",
            adjusted_percentage="0",
            record_weighted_score="0",
            by_division={},
        )

    wrestler_records = record_by_usaw[usaw_number]
    if division not in wrestler_records.by_division:
        wrestler_records.by_division[division] = DivisionRecord(win=0, loss=0)

    division_record = wrestler_records.by_division[division]
    if win:
        wrestler_records.win += 1
        division_record.win += 1
    else:
        wrestler_records.loss += 1
        division_record.loss += 1


def _division_sort(division: bracket_util.Division) -> str:
    return division.value


def _division_numeric(division: bracket_util.Division) -> int:
    if division == bracket_util.Division.GIRLS_TOT:
        return 1

    if division == bracket_util.Division.TOT:
        return 2

    if division == bracket_util.Division.GIRLS_BANTAM:
        return 2

    if division == bracket_util.Division.BANTAM:
        return 3

    if division == bracket_util.Division.GIRLS_INTERMEDIATE:
        return 3

    if division == bracket_util.Division.INTERMEDIATE:
        return 4

    if division == bracket_util.Division.GIRLS_NOVICE:
        return 4

    if division == bracket_util.Division.NOVICE:
        return 5

    if division == bracket_util.Division.GIRLS_SENIOR:
        return 5

    if division == bracket_util.Division.SENIOR:
        return 6

    # TODO: We really need to sort these out
    if division == bracket_util.Division.GIRLS_OPEN:
        return 5

    raise NotImplementedError("Unsupported division", division)


def _get_record_weighted_score(records: Records) -> float:
    total_score = 0.0
    for division, division_record in records.by_division.items():
        division_up = _division_numeric(division)
        division_winning_percentage = division_record.win / (
            division_record.win + division_record.loss
        )
        weight = (1.5) ** division_up
        if not isinstance(weight, float):
            raise NotImplementedError("Unexpected weight", type(weight), weight)

        total_score += weight * division_winning_percentage

    total_score_decimal = decimal.Decimal(str(total_score)).quantize(
        decimal.Decimal("0.001")
    )
    return total_score_decimal


def _sort_records(records: Records) -> Records:
    sorted_keys = sorted(records.by_division.keys(), key=_division_sort)
    by_division = {key: records.by_division[key] for key in sorted_keys}
    winning_percentage_float = records.win / (records.win + records.loss)
    adjusted_percentage_float = (records.win + 5) / (records.win + records.loss + 10)
    winning_percentage = decimal.Decimal(str(winning_percentage_float)).quantize(
        decimal.Decimal("0.001")
    )
    adjusted_percentage = decimal.Decimal(str(adjusted_percentage_float)).quantize(
        decimal.Decimal("0.001")
    )
    record_weighted_score = _get_record_weighted_score(records)
    return Records(
        win=records.win,
        loss=records.loss,
        winning_percentage=winning_percentage,
        adjusted_percentage=adjusted_percentage,
        record_weighted_score=record_weighted_score,
        by_division=by_division,
    )


def save_records(record_by_usaw: dict[str, Records]) -> None:
    if not record_by_usaw:
        raise NotImplementedError("No records found")

    sorted_usaw = sorted(record_by_usaw.keys(), key=int)
    sorted_output = {key: _sort_records(record_by_usaw[key]) for key in sorted_usaw}

    as_root = _AllRecords(root=sorted_output)
    as_json = as_root.model_dump_json(indent=2)

    filename = _HERE / "_parsed-data" / "win-loss.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


def load_records() -> dict[str, Records]:
    filename = _HERE / "_parsed-data" / "win-loss.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _AllRecords.model_validate_json(as_json)
    return validated.root
