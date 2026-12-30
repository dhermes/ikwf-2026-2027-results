import decimal
import pathlib

import pydantic

import bracket_util

_HERE = pathlib.Path(__file__).resolve().parent
_DOMINANCE_DECISION = 1.0
_DOMINANCE_MAJOR_DECISION = 1.25
_DOMINANCE_TECH_FALL = 1.5
_DOMINANCE_FALL = 1.5


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class DivisionRecord(_ForbidExtra):
    win: int
    loss: int
    decision_count: int
    major_decision_count: int
    tech_fall_count: int
    fall_count: int


class Records(_ForbidExtra):
    win: int
    loss: int
    by_division: dict[bracket_util.Division, DivisionRecord]


class _AllRecords(pydantic.RootModel[dict[str, Records]]):
    pass


def add_result(
    record_by_usaw: dict[str, Records],
    division: bracket_util.Division,
    usaw_number: str | None,
    *,
    win: bool,
    win_type: bracket_util.WinType,
) -> None:
    if usaw_number is None:
        return

    if usaw_number not in record_by_usaw:
        record_by_usaw[usaw_number] = Records(win=0, loss=0, by_division={})

    wrestler_records = record_by_usaw[usaw_number]
    if division not in wrestler_records.by_division:
        wrestler_records.by_division[division] = DivisionRecord(
            win=0,
            loss=0,
            decision_count=0,
            major_decision_count=0,
            tech_fall_count=0,
            fall_count=0,
        )

    division_record = wrestler_records.by_division[division]
    if win:
        wrestler_records.win += 1
        division_record.win += 1
        if win_type == bracket_util.WinType.DECISION:
            division_record.decision_count += 1
        elif win_type == bracket_util.WinType.MAJOR_DECISION:
            division_record.major_decision_count += 1
        elif win_type == bracket_util.WinType.TECH_FALL:
            division_record.tech_fall_count += 1
        elif win_type == bracket_util.WinType.FALL:
            division_record.fall_count += 1
        else:
            raise NotImplementedError("Unknown win type", win_type)
    else:
        wrestler_records.loss += 1
        division_record.loss += 1


def _division_sort(division: bracket_util.Division) -> str:
    return division.value


def _sort_records(records: Records) -> Records:
    sorted_keys = sorted(records.by_division.keys(), key=_division_sort)
    by_division = {key: records.by_division[key] for key in sorted_keys}
    return Records(win=records.win, loss=records.loss, by_division=by_division)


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


def _get_division_multiplier(division: bracket_util.Division) -> float:
    if division == bracket_util.Division.GIRLS_TOT:
        return 1.25

    if division in (bracket_util.Division.TOT, bracket_util.Division.GIRLS_BANTAM):
        return 1.5625

    if division in (
        bracket_util.Division.BANTAM,
        bracket_util.Division.GIRLS_INTERMEDIATE,
    ):
        return 1.953125

    if division in (
        bracket_util.Division.INTERMEDIATE,
        bracket_util.Division.GIRLS_NOVICE,
    ):
        return 2.44140625

    if division in (bracket_util.Division.NOVICE, bracket_util.Division.GIRLS_SENIOR):
        return 3.0517578125

    if division == bracket_util.Division.SENIOR:
        return 3.814697265625

    raise NotImplementedError("Unsupported division", division)


def get_record_weighted_score(
    division: bracket_util.Division, records: Records
) -> float:
    weighted_win = 5.0
    weighted_loss = 5.0
    division_multiplier = _get_division_multiplier(division)
    for target_division, division_record in records.by_division.items():
        target_multiplier = _get_division_multiplier(target_division)
        result_weight = target_multiplier / division_multiplier
        weighted_win += (
            _DOMINANCE_DECISION * result_weight * division_record.decision_count
        )
        weighted_win += (
            _DOMINANCE_MAJOR_DECISION
            * result_weight
            * division_record.major_decision_count
        )
        weighted_win += (
            _DOMINANCE_TECH_FALL * result_weight * division_record.tech_fall_count
        )
        weighted_win += _DOMINANCE_FALL * result_weight * division_record.fall_count
        weighted_loss += division_record.loss / result_weight

    total_score = weighted_win / (weighted_win + weighted_loss)
    total_score_decimal = decimal.Decimal(str(total_score)).quantize(
        decimal.Decimal("0.001")
    )
    return total_score_decimal


class PreviousYearResult(_ForbidExtra):
    division: bracket_util.Division
    weight: int
    name: str
    club: str
    placement_sectional: str
    sectional: str
    usaw_number: str
    placement_state: str

    def show_placement(self) -> str:
        division_str = bracket_util.division_display(self.division)
        bracket_str = f"{division_str} {self.weight}"

        if self.placement_state == "":
            if self.placement_sectional == "1st":
                return f"Sectional Champion, {bracket_str}"

            return f"State Qualifier, {bracket_str}"

        if self.placement_state == "1st":
            return f"State Champion, {bracket_str}"

        if self.placement_state == "2nd":
            return f"State Finalist (2nd), {bracket_str}"

        return f"State Placer ({self.placement_state}), {bracket_str}"


class _PreviousYearResults(pydantic.RootModel[dict[str, PreviousYearResult]]):
    pass


def load_previous_year_results() -> dict[str, PreviousYearResult]:
    filename = _HERE / "_parsed-data" / "2026-state-qualifiers.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _PreviousYearResults.model_validate_json(as_json)
    return validated.root


class _DictStrStr(pydantic.RootModel[dict[str, str]]):
    pass


def load_previous_year_info() -> dict[str, str]:
    filename = _HERE / "_parsed-data" / "2026-info.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _DictStrStr.model_validate_json(as_json)
    return validated.root
