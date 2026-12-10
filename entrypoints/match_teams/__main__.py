import club_util
import flowrestling
import usabracketing


def _normalize_name(team_name: str) -> str:
    normalized = team_name.lower()
    parts = normalized.split()
    return " ".join(parts)


def _match_team_name(event_team_name: str, club_names: dict[str, str]) -> str | None:
    normalized = _normalize_name(event_team_name)
    if normalized in club_names:
        return club_names[normalized]

    if normalized.endswith(" wc"):
        without_wc = normalized[:-3]
        alternate_key = f"{without_wc} wrestling club"
        if alternate_key in club_names:
            return club_names[alternate_key]

    if normalized.endswith(" wrestling"):
        alternate_key = f"{normalized} club"
        if alternate_key in club_names:
            return club_names[alternate_key]

    if normalized.startswith("jr "):
        without_jr = normalized[3:]
        alternate_key = f"junior {without_jr}"
        if alternate_key in club_names:
            return club_names[alternate_key]

    return None


def _handle_flowrestling_event(
    event: flowrestling.Event,
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    club_names: dict[str, str],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"flowrestling::{event_id}"

    all_participants = flowrestling.load_all_participants(event_id)
    team_names_set: set[str] = set()
    for participant in all_participants:
        team_name = participant.team_name
        if team_name is not None:
            team_names_set.add(team_name)

    team_names = sorted(team_names_set, key=_normalize_name)
    event_mapped_teams: dict[str, club_util.MappedTeam] = {}
    for team_name in team_names:
        club_name = _match_team_name(team_name, club_names)
        mapped_team = club_util.MappedTeam(
            event_team_name=team_name, club_name=club_name, unmatched_reason=None
        )
        event_mapped_teams[team_name] = mapped_team

    mapped_teams[prefixed_event_id] = event_mapped_teams


def _handle_flowrestling_events(
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]], club_names: dict[str, str]
) -> None:
    events = flowrestling.get_events()
    for event in events:
        _handle_flowrestling_event(event, mapped_teams, club_names)


def _handle_usabracketing_event(
    event: usabracketing.Event,
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    club_names: dict[str, str],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"usabracketing::{event_id}"
    mapped_teams[prefixed_event_id] = {}


def _handle_usabracketing_events(
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]], club_names: dict[str, str]
) -> None:
    events = usabracketing.get_events()
    for event in events:
        _handle_usabracketing_event(event, mapped_teams, club_names)


def main() -> None:
    mapped_teams = club_util.load_mapped_teams()
    rosters = club_util.load_rosters()
    club_names = {
        _normalize_name(club_info.club_name): club_info.club_name
        for club_info in rosters
    }

    _handle_flowrestling_events(mapped_teams, club_names)
    _handle_usabracketing_events(mapped_teams, club_names)

    club_util.save_mapped_teams(mapped_teams)


if __name__ == "__main__":
    main()
