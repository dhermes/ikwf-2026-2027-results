import datetime
import pathlib
import urllib.parse

import pydantic

import flowrestling
import usabracketing

_HERE = pathlib.Path(__file__).resolve().parent
_ROOT = _HERE.parent.parent


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class _Event(_ForbidExtra):
    event_date: datetime.date
    href: str
    name: str


class _Events(pydantic.RootModel[list[_Event]]):
    pass


def _save_events(events: list[_Event]) -> None:
    to_serialize = _Events(root=events)
    as_json = to_serialize.model_dump_json(indent=2)

    filename = _ROOT / "_parsed-data" / "events-for-site.json"
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
        file_obj.write("\n")


def _sort_key(event: _Event) -> tuple[datetime.date, str]:
    return event.event_date, event.name


def main() -> None:
    events: list[_Event] = []
    for event in flowrestling.get_events():
        quoted_event_id = urllib.parse.quote(event.event_id)
        href = f"https://www.flowrestling.org/events/{quoted_event_id}/information"
        events.append(_Event(event_date=event.event_date, href=href, name=event.name))

    for event in usabracketing.get_events():
        quoted_event_id = urllib.parse.quote(event.event_id)
        href = f"https://www.usabracketing.com/events/{quoted_event_id}"
        events.append(_Event(event_date=event.event_date, href=href, name=event.name))

    events.sort(key=_sort_key)

    _save_events(events)


if __name__ == "__main__":
    main()
