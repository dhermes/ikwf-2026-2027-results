import pydantic


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


AthleteWeightKey = tuple[str, str, str]


class AthleteWeight(_ForbidExtra):
    name: str
    group: str
    team: str
    team_state: str | None
    weight: float | None

    def to_key(self) -> AthleteWeightKey:
        return self.name, self.group, self.team
