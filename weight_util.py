import datetime
import decimal
import pathlib

import pydantic

import bracket_util
import club_util

_HERE = pathlib.Path(__file__).resolve().parent


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


WeighInKey = tuple[datetime.date, decimal.Decimal | None]


class WeighIn(_ForbidExtra):
    event_date: datetime.date
    weight: decimal.Decimal | None

    def to_key(self) -> WeighInKey:
        return self.event_date, self.weight


class MapWrestlerInfo(_ForbidExtra):
    ikwf_age: int
    gender: club_util.Gender
    weigh_ins: dict[WeighInKey, WeighIn]


class WeightClass(_ForbidExtra):
    division: bracket_util.Division
    weight: int
    primary: bool


class WrestlerInfo(_ForbidExtra):
    ikwf_age: int
    gender: club_util.Gender
    weigh_ins: list[WeighIn]
    projected_weight: decimal.Decimal
    projected_weight_classes: list[WeightClass]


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
    if usaw_number is None:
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

    sorted_usaw = sorted(wrestler_info_by_usaw.keys(), key=int)
    sorted_output: dict[str, WrestlerInfo] = {}
    for key in sorted_usaw:
        wrestler_info = wrestler_info_by_usaw[key]
        weigh_in_keys = sorted(wrestler_info.weigh_ins.keys())
        weigh_ins = [
            wrestler_info.weigh_ins[weigh_in_key] for weigh_in_key in weigh_in_keys
        ]
        projected_weight = _project_weight(weigh_ins)
        if projected_weight is None:
            continue

        projected_weight_classes = _get_projected_weight_classes(
            wrestler_info.gender, wrestler_info.ikwf_age, projected_weight
        )

        sorted_output[key] = WrestlerInfo(
            ikwf_age=wrestler_info.ikwf_age,
            gender=wrestler_info.gender,
            weigh_ins=weigh_ins,
            projected_weight=projected_weight,
            projected_weight_classes=projected_weight_classes,
        )

    as_root = _SerializeWrestlerInfo(root=sorted_output)
    as_json = as_root.model_dump_json(indent=2)

    filename = _HERE / "_parsed-data" / "weigh-ins.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


def load_wrestler_info() -> dict[str, WrestlerInfo]:
    filename = _HERE / "_parsed-data" / "weigh-ins.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _SerializeWrestlerInfo.model_validate_json(as_json)
    return validated.root


def _project_weight(
    weigh_ins: list[WeighIn], *, _half_life_days: float = 30.0
) -> decimal.Decimal | None:
    latest_date = max(w.event_date for w in weigh_ins)

    weighted_sum = 0.0
    half_life_weight_total = 0.0

    for weigh_in in weigh_ins:
        if weigh_in.weight is None:
            continue

        age_days = (latest_date - weigh_in.event_date).days
        half_life_period = age_days / _half_life_days

        half_life_weight = 0.5**half_life_period
        if not isinstance(half_life_weight, float):
            raise NotImplementedError(
                "Invariant violation", half_life_weight, half_life_period
            )

        weighted_sum += float(weigh_in.weight) * half_life_weight
        half_life_weight_total += half_life_weight

    if half_life_weight_total == 0.0:
        return None

    weighted_projection = weighted_sum / half_life_weight_total
    projected_weight = decimal.Decimal(str(weighted_projection)).quantize(
        decimal.Decimal("0.01")
    )
    return projected_weight


def _get_age_groups(
    gender: club_util.Gender, ikwf_age: int
) -> tuple[bracket_util.Division, ...]:
    if gender == club_util.Gender.MALE:
        if ikwf_age in (6, 7):
            return (bracket_util.Division.BANTAM,)

        if ikwf_age == 8:
            return (bracket_util.Division.BANTAM, bracket_util.Division.INTERMEDIATE)

        if ikwf_age == 9:
            return (bracket_util.Division.INTERMEDIATE,)

        if ikwf_age == 10:
            return (bracket_util.Division.INTERMEDIATE, bracket_util.Division.NOVICE)

        if ikwf_age == 11:
            return (bracket_util.Division.NOVICE,)

        if ikwf_age == 12:
            return (bracket_util.Division.NOVICE, bracket_util.Division.SENIOR)

        if ikwf_age in (13, 14):
            return (bracket_util.Division.SENIOR,)

        return ()

    if gender == club_util.Gender.FEMALE:
        if ikwf_age in (6, 7):
            return (bracket_util.Division.GIRLS_BANTAM,)

        if ikwf_age == 8:
            return (
                bracket_util.Division.GIRLS_BANTAM,
                bracket_util.Division.GIRLS_INTERMEDIATE,
            )

        if ikwf_age == 9:
            return (bracket_util.Division.GIRLS_INTERMEDIATE,)

        if ikwf_age == 10:
            return (
                bracket_util.Division.GIRLS_INTERMEDIATE,
                bracket_util.Division.GIRLS_NOVICE,
            )

        if ikwf_age == 11:
            return (bracket_util.Division.GIRLS_NOVICE,)

        if ikwf_age == 12:
            return (
                bracket_util.Division.GIRLS_NOVICE,
                bracket_util.Division.GIRLS_SENIOR,
            )

        if ikwf_age in (13, 14):
            return (bracket_util.Division.GIRLS_SENIOR,)

        return ()

    raise NotImplementedError("Unknown gender", gender)


def get_weight_classes(division: bracket_util.Division) -> tuple[int, ...]:
    if division == bracket_util.Division.BANTAM:
        return (43, 46, 49, 52, 55, 58, 62, 66, 70, 76, 84, 95, 120)

    if division == bracket_util.Division.INTERMEDIATE:
        return (55, 59, 64, 69, 74, 79, 84, 90, 98, 108, 122, 148, 177)

    if division == bracket_util.Division.NOVICE:
        return (60, 64, 69, 74, 80, 86, 93, 100, 108, 116, 125, 134, 154, 178, 215)

    if division == bracket_util.Division.SENIOR:
        return (
            74,
            79,
            84,
            90,
            96,
            103,
            110,
            118,
            126,
            135,
            144,
            154,
            164,
            176,
            188,
            215,
            275,
        )

    if division == bracket_util.Division.GIRLS_BANTAM:
        return (45, 50, 55, 61, 67, 74, 85, 95, 115)

    if division == bracket_util.Division.GIRLS_INTERMEDIATE:
        return (53, 57, 62, 67, 72, 77, 82, 88, 95, 115, 135)

    if division == bracket_util.Division.GIRLS_NOVICE:
        return (63, 68, 74, 80, 85, 90, 96, 102, 108, 115, 125, 140, 185)

    if division == bracket_util.Division.GIRLS_SENIOR:
        return (
            75,
            80,
            85,
            90,
            95,
            100,
            105,
            110,
            115,
            120,
            125,
            130,
            135,
            145,
            185,
            240,
        )

    raise NotImplementedError("Unknown division", division)


def _match_weights(
    projected_weight: decimal.Decimal,
    weight_classes: tuple[int, ...],
    *,
    _tolerance: decimal.Decimal = decimal.Decimal("1.05"),
) -> list[int]:
    # NOTE: Assume `weight_classes` is ordered
    for i, upper in enumerate(weight_classes):
        if projected_weight > upper:
            continue

        if i == 0:
            return [upper]

        lower = weight_classes[i - 1]
        lower_buffer = _tolerance * lower
        if projected_weight > lower_buffer:
            return [upper]

        return [lower, upper]

    lower = weight_classes[-1]
    lower_buffer = _tolerance * lower
    if projected_weight <= lower_buffer:
        return [lower]

    return []


def _set_primary_weight(ikwf_age: int, weight_classes: list[WeightClass]) -> None:
    if not weight_classes:
        return

    if ikwf_age < 7:
        return

    min_index: int | None = None
    min_division: bracket_util.Division | None = None
    by_division: dict[bracket_util.Division, list[int]] = {}
    for weight_class in weight_classes:
        index = bracket_util.division_index(weight_class.division)
        by_division.setdefault(weight_class.division, [])
        by_division[weight_class.division].append(weight_class.weight)
        if min_index is None or index < min_index:
            min_index = index
            min_division = weight_class.division

    if min_division is None:
        raise NotImplementedError("Unexpected invariant violation")

    primary_weight = max(by_division[min_division])
    for weight_class in weight_classes:
        if weight_class.division != min_division:
            weight_class.primary = False
            continue

        if weight_class.weight != primary_weight:
            weight_class.primary = False
            continue

        weight_class.primary = True


def _get_projected_weight_classes(
    gender: club_util.Gender, ikwf_age: int, projected_weight: decimal.Decimal
) -> list[WeightClass]:
    divisions = _get_age_groups(gender, ikwf_age)

    projected_weight_classes: list[WeightClass] = []
    for division in divisions:
        weight_classes = get_weight_classes(division)
        matched_weights = _match_weights(projected_weight, weight_classes)
        for weight in matched_weights:
            projected_weight_classes.append(
                WeightClass(division=division, weight=weight, primary=False)
            )

    _set_primary_weight(ikwf_age, projected_weight_classes)

    return projected_weight_classes
