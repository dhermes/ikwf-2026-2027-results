import pathlib

import pydantic

import bracket_util

_HERE = pathlib.Path(__file__).resolve().parent
_ROOT = _HERE.parent.parent


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class _DivisionRecord(_ForbidExtra):
    win: int
    loss: int


class _Records(_ForbidExtra):
    win: int
    loss: int
    by_division: dict[bracket_util.Division, _DivisionRecord]


class _AllRecords(pydantic.RootModel[dict[str, _Records]]):
    pass


def _add_result(
    record_by_usaw: dict[str, _Records],
    division: bracket_util.Division,
    usaw_number: str | None,
    *,
    win: bool,
) -> None:
    if usaw_number is None:
        return

    if usaw_number not in record_by_usaw:
        record_by_usaw[usaw_number] = _Records(win=0, loss=0, by_division={})

    wrestler_records = record_by_usaw[usaw_number]
    if division not in wrestler_records.by_division:
        wrestler_records.by_division[division] = _DivisionRecord(win=0, loss=0)

    division_record = wrestler_records.by_division[division]
    if win:
        wrestler_records.win += 1
        division_record.win += 1
    else:
        wrestler_records.loss += 1
        division_record.loss += 1


def _division_sort(division: bracket_util.Division) -> str:
    return division.value


def _sort_records(records: _Records) -> _Records:
    sorted_keys = sorted(records.by_division.keys(), key=_division_sort)
    by_division = {key: records.by_division[key] for key in sorted_keys}
    return _Records(win=records.win, loss=records.loss, by_division=by_division)


def _save_records(record_by_usaw: dict[str, _Records]) -> None:
    if not record_by_usaw:
        raise NotImplementedError("No records found")

    sorted_usaw = sorted(record_by_usaw.keys(), key=int)
    sorted_output = {key: _sort_records(record_by_usaw[key]) for key in sorted_usaw}

    as_root = _AllRecords(root=sorted_output)
    as_json = as_root.model_dump_json(indent=2)

    filename = _ROOT / "_parsed-data" / "win-loss.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


def main() -> None:
    joined_results = bracket_util.load_joined_results()
    record_by_usaw: dict[str, _Records] = {}
    for joined_result in joined_results:
        _add_result(
            record_by_usaw,
            joined_result.division,
            joined_result.winner_usaw_number,
            win=True,
        )
        _add_result(
            record_by_usaw,
            joined_result.division,
            joined_result.loser_usaw_number,
            win=False,
        )

    _save_records(record_by_usaw)


if __name__ == "__main__":
    main()
