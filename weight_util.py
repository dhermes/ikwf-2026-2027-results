import datetime
import decimal
import pathlib

import pydantic

import club_util

_HERE = pathlib.Path(__file__).resolve().parent


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


WeighInKey = tuple[datetime.date, decimal.Decimal]


class WeighIn(_ForbidExtra):
    event_date: datetime.date
    weight: decimal.Decimal

    def to_key(self) -> WeighInKey:
        return self.event_date, self.weight


class MapWrestlerInfo(_ForbidExtra):
    ikwf_age: int
    gender: club_util.Gender
    weigh_ins: dict[WeighInKey, WeighIn]


class WrestlerInfo(_ForbidExtra):
    ikwf_age: int
    gender: club_util.Gender
    weigh_ins: list[WeighIn]


class _SerializeWrestlerInfo(pydantic.RootModel[dict[str, WrestlerInfo]]):
    pass


def add_weigh_in(
    wrestler_info_by_usaw: dict[str, MapWrestlerInfo],
    event_date: datetime.date,
    usaw_number: str | None,
    weight: decimal.Decimal | None,
    ikwf_age: int | None,
    *,
    male_female: dict[str, club_util.Gender],
) -> None:
    if usaw_number is None or weight is None:
        return

    if ikwf_age is None:
        raise ValueError("Unexpected missing age", usaw_number)

    gender = male_female[usaw_number]
    if usaw_number not in wrestler_info_by_usaw:
        wrestler_info_by_usaw[usaw_number] = MapWrestlerInfo(
            ikwf_age=ikwf_age, gender=gender, weigh_ins={}
        )

    wrestler_info = wrestler_info_by_usaw[usaw_number]
    if wrestler_info.ikwf_age != ikwf_age:
        raise ValueError("Unexpected IKWF age mismatch", usaw_number)

    if wrestler_info.gender != gender:
        raise ValueError("Unexpected IKWF gender mismatch", usaw_number)

    weigh_in = WeighIn(event_date=event_date, weight=weight)
    key = weigh_in.to_key()
    wrestler_info.weigh_ins[key] = weigh_in


def save_wrestler_info(wrestler_info_by_usaw: dict[str, MapWrestlerInfo]) -> None:
    if not wrestler_info_by_usaw:
        raise NotImplementedError("No wrestler info found")

    sorted_usaw = sorted(wrestler_info_by_usaw.keys())
    sorted_output: dict[str, WrestlerInfo] = {}
    for key in sorted_usaw:
        wrestler_info = wrestler_info_by_usaw[key]
        weigh_in_keys = sorted(wrestler_info.weigh_ins.keys())
        sorted_output[key] = WrestlerInfo(
            ikwf_age=wrestler_info.ikwf_age,
            gender=wrestler_info.gender,
            weigh_ins=[
                wrestler_info.weigh_ins[weigh_in_key] for weigh_in_key in weigh_in_keys
            ],
        )

    as_root = _SerializeWrestlerInfo(root=sorted_output)
    as_json = as_root.model_dump_json(indent=2)

    filename = _HERE / "_parsed-data" / "weigh-ins.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")
