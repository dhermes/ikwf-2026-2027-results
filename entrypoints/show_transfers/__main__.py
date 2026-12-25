import csv
import pathlib

import pydantic

import club_util
import record_util

_HERE = pathlib.Path(__file__).resolve().parent
_ROOT = _HERE.parent.parent

_RENAMES = {
    "Aurora Wrestling Club": "Aurora Tomcat Wrestling Club",
    "Combative Sports Athletic Center Wrestling": "Purler Athletic Center WC",
    "Homewood-Flossmoor RTC": "HF Vikings WC",
    "Midway WC": "EPTC Midway WC",
    "Young Warrior Wrestling Academy": "Granite City Young Warriors Wrestling",
}


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class _Transfer(_ForbidExtra):
    usaw_number: str = pydantic.Field(alias="USAW Number")
    name: str = pydantic.Field(alias="Name")
    current_club: str = pydantic.Field(alias="Current club")
    previous_year_club: str = pydantic.Field(alias="Previous year club")
    placement: str = pydantic.Field(alias="Placement")


def _sort_transfer(transfer: _Transfer) -> tuple[str, str, str, str]:
    return (
        transfer.current_club,
        transfer.previous_year_club,
        transfer.name,
        transfer.usaw_number,
    )


class _Transfers(pydantic.RootModel[list[_Transfer]]):
    pass


def _save_transfers(transfers: list[_Transfer]) -> None:
    if not transfers:
        raise NotImplementedError("No transfers found")

    as_root = _Transfers(root=transfers)
    as_python = as_root.model_dump(mode="json", by_alias=True)

    column_names = list(as_python[0].keys())

    filename = _ROOT / "_parsed-data" / "transfers.csv"
    with open(filename, "w") as file_obj:
        writer = csv.DictWriter(file_obj, fieldnames=column_names)
        writer.writeheader()
        writer.writerows(as_python)


def main() -> None:
    usaw_roster_map = club_util.get_usaw_roster_map()
    previous_year_results = record_util.load_previous_year_results()

    transfers: list[_Transfer] = []
    for usaw_number, previous_year_result in previous_year_results.items():
        rostered_athlete = usaw_roster_map.get(usaw_number)
        if rostered_athlete is None:
            continue

        current_club = rostered_athlete.club_name
        previous_year_club = previous_year_result.club
        previous_normalized = _RENAMES.get(previous_year_club, previous_year_club)
        if current_club == previous_normalized:
            continue

        placement = previous_year_result.show_placement()
        transfers.append(
            _Transfer(
                usaw_number=usaw_number,
                name=rostered_athlete.name,
                current_club=current_club,
                previous_year_club=previous_year_club,
                placement=placement,
            )
        )

    transfers.sort(key=_sort_transfer)
    _save_transfers(transfers)


if __name__ == "__main__":
    main()
