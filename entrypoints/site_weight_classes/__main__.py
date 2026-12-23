import pydantic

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


def main() -> None:
    usaw_roster_map = _get_usaw_roster_map()
    records = record_util.load_records()
    wrestler_info = weight_util.load_wrestler_info()


if __name__ == "__main__":
    main()
