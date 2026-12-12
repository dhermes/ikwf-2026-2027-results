import club_util
import flowrestling
import usabracketing

_CUSTOM_MATCHES = {"darvin lu": "guanda darvin lu"}


def _get_participant_key(full_name: str, team_name: str) -> str:
    return f"{full_name}::{team_name}"


def _normalize_name(athlete_name: str) -> str:
    normalized = athlete_name.lower()
    normalized = normalized.replace("`", "")
    normalized = normalized.replace("\u2019", "")
    normalized = normalized.replace("?", "")
    normalized = normalized.replace("(", "")
    normalized = normalized.replace(")", "")
    normalized = normalized.replace(".", "")
    parts = normalized.split()
    return " ".join(parts)


def _name_matches(normalized_name1: str, normalized_name2: str) -> bool:
    if normalized_name1 == normalized_name2:
        return True

    if normalized_name1 in _CUSTOM_MATCHES:
        alternate_name = _CUSTOM_MATCHES[normalized_name1]
        if alternate_name == normalized_name2:
            return True

    if normalized_name1 == f"{normalized_name2} jr":
        return True

    return f"{normalized_name1} jr" == normalized_name2


def _match_athletes(
    event_athlete_name: str, athletes: list[club_util.Athlete]
) -> list[club_util.Athlete]:
    normalized = _normalize_name(event_athlete_name)

    matched: list[club_util.Athlete] = []
    for athlete in athletes:
        athlete_name = _normalize_name(athlete.name)
        if _name_matches(normalized, athlete_name):
            matched.append(athlete)

    return matched


def _map_from_matched_team(
    event_athlete_name: str,
    event_team_name: str,
    club_info: club_util.ClubInfo,
) -> club_util.MappedAthlete:
    matched = _match_athletes(event_athlete_name, club_info.athletes)
    if len(matched) == 0:
        club_athlete = None
    elif len(matched) == 1:
        athlete = matched[0]
        club_athlete = club_util.ClubAthlete(
            usaw_number=athlete.usaw_number,
            name=athlete.name,
            ikwf_age=athlete.ikwf_age,
            club_name=club_info.club_name,
        )
    else:
        raise ValueError(
            "Multiple athletes match the same name",
            event_athlete_name,
            event_team_name,
            matched,
        )

    return club_util.MappedAthlete(
        event_athlete_name=event_athlete_name,
        event_team_name=event_team_name,
        club_name=club_info.club_name,
        athlete=club_athlete,
        unmatched_reason=None,
    )


def _handle_flowrestling_event(
    event: flowrestling.Event,
    roster_map: dict[str, club_util.ClubInfo],
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"flowrestling::{event_id}"
    if prefixed_event_id not in mapped_athletes:
        mapped_athletes[prefixed_event_id] = {}

    event_mapped_teams = mapped_teams[prefixed_event_id]
    event_mapped_athletes = mapped_athletes[prefixed_event_id]
    all_participants = flowrestling.load_all_participants(event_id)
    for participant in all_participants:
        full_name = participant.full_name()
        team_name = participant.team_name or ""
        participant_key = _get_participant_key(full_name, team_name)
        existing = event_mapped_athletes.get(participant_key)
        if existing is not None and not existing.match_needed():
            continue

        if full_name == "Forfeit":
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                athlete=None,
                unmatched_reason="Invalid: Forfeit",
            )
            event_mapped_athletes[participant_key] = mapped_athlete
            continue

        mapped_team = event_mapped_teams.get(team_name)
        if mapped_team is None:
            raise ValueError("Athlete team name not mapped", team_name)

        if mapped_team.club_name is not None:
            club_info = roster_map[mapped_team.club_name]
            mapped_athlete = _map_from_matched_team(full_name, team_name, club_info)
        elif mapped_team.unmatched_reason is not None:
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                athlete=None,
                unmatched_reason=f"[TEAM]: {mapped_team.unmatched_reason}",
            )
        else:
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                athlete=None,
                unmatched_reason=None,
            )

        event_mapped_athletes[participant_key] = mapped_athlete


def _handle_flowrestling_events(
    roster_map: dict[str, club_util.ClubInfo],
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
) -> None:
    events = flowrestling.get_events()
    for event in events:
        _handle_flowrestling_event(event, roster_map, mapped_teams, mapped_athletes)


def _handle_usabracketing_event(
    event: usabracketing.Event,
    roster_map: dict[str, club_util.ClubInfo],
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"usabracketing::{event_id}"
    if prefixed_event_id not in mapped_athletes:
        mapped_athletes[prefixed_event_id] = {}

    event_mapped_teams = mapped_teams[prefixed_event_id]
    event_mapped_athletes = mapped_athletes[prefixed_event_id]
    all_participants = usabracketing.load_all_participants(event_id)
    for athlete_weight in all_participants:
        full_name = athlete_weight.name
        team_name = athlete_weight.team
        participant_key = _get_participant_key(full_name, team_name)
        existing = event_mapped_athletes.get(participant_key)
        if existing is not None and not existing.match_needed():
            continue

        if team_name == "":
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                athlete=None,
                unmatched_reason=None,
            )
            event_mapped_athletes[participant_key] = mapped_athlete
            continue

        mapped_team = event_mapped_teams.get(team_name)
        if mapped_team is None:
            raise ValueError("Athlete team name not mapped", team_name)

        if mapped_team.club_name is not None:
            club_info = roster_map[mapped_team.club_name]
            mapped_athlete = _map_from_matched_team(full_name, team_name, club_info)
        elif mapped_team.unmatched_reason is not None:
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                athlete=None,
                unmatched_reason=f"[TEAM]: {mapped_team.unmatched_reason}",
            )
        else:
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                athlete=None,
                unmatched_reason=None,
            )

        event_mapped_athletes[participant_key] = mapped_athlete


def _handle_usabracketing_events(
    roster_map: dict[str, club_util.ClubInfo],
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
) -> None:
    events = usabracketing.get_events()
    for event in events:
        _handle_usabracketing_event(event, roster_map, mapped_teams, mapped_athletes)


def _report_unmatched(
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
) -> None:
    for event_id, event_mapped_athletes in mapped_athletes.items():
        for mapped_athlete in event_mapped_athletes.values():
            if not mapped_athlete.match_needed():
                continue

            print(
                f"Unmatched: {mapped_athlete.event_athlete_name}, "
                f"{mapped_athlete.event_team_name} ({event_id})"
            )


def main() -> None:
    rosters = club_util.load_rosters()
    roster_map = {club_info.club_name: club_info for club_info in rosters}
    if len(roster_map) != len(rosters):
        raise ValueError("Duplicate club name")

    mapped_teams = club_util.load_mapped_teams()
    mapped_athletes = club_util.load_mapped_athletes()

    _handle_flowrestling_events(roster_map, mapped_teams, mapped_athletes)
    _handle_usabracketing_events(roster_map, mapped_teams, mapped_athletes)

    _report_unmatched(mapped_athletes)

    club_util.save_mapped_athletes(mapped_athletes)


if __name__ == "__main__":
    main()
