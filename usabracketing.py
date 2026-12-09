import datetime
import pathlib

import pydantic

_HERE = pathlib.Path(__file__).resolve().parent


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class Event(_ForbidExtra):
    event_id: str
    name: str
    event_date: datetime.date


def get_events() -> list[Event]:
    return [
        Event(
            event_id="4fa1b4ba-5f02-4899-bd38-56cde9a63cce",
            name="Edwardsville Beginners/Girls Tournament",
            event_date="2026-12-05",
        ),
        Event(
            event_id="5452735b-da0a-448c-8800-8b3db9d89055",
            name="Southern Illinois Bulldogs Tot Bash",
            event_date="2026-12-05",
        ),
        Event(
            event_id="fe8065dc-b62b-489e-a265-d3783da92b18",
            name="Warrensburg-Latham Cardinal Cradle Classic",
            event_date="2026-12-06",
        ),
        Event(
            event_id="a3492131-d6a4-4a2a-940d-dc5463639547",
            name="43rd Annual Bulls Wrestling Tournament",
            event_date="2026-12-06",
        ),
        Event(
            event_id="5b1c55e8-dc00-4e0a-a425-ef7103e8a644",
            name="Fox Lake Beginners Tournament",
            event_date="2026-12-06",
        ),
        Event(
            event_id="5d2c96c9-683e-4adc-bba2-92c8f6b1292d",
            name="Peoria Razorback Season Opener",
            event_date="2026-12-06",
        ),
        Event(
            event_id="4e4e9a9c-36cb-4aa1-8d45-1b5aac1cc18a",
            name="Capture The Eagle",
            event_date="2026-12-06",
        ),
        Event(
            event_id="9c6f682e-9d13-4c07-9d2f-1f2cc6ea9770",
            name="Railer Rumble",
            event_date="2026-12-06",
        ),
        Event(
            event_id="ead3e15d-232c-41d4-a3d9-9a75197b9ca1",
            name="Clash of the Titans",
            event_date="2026-12-06",
        ),
    ]
