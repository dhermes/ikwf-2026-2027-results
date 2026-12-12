import club_util
import flowrestling
import usabracketing


def _get_participant_key(full_name: str, team_name: str) -> str:
    return f"{full_name}::{team_name}"


def _map_from_matched_team(
    event_athlete_name: str, event_team_name: str, club_name: str
) -> club_util.MappedAthlete:
    return club_util.MappedAthlete(
        event_athlete_name=event_athlete_name,
        event_team_name=event_team_name,
        club_name=club_name,
        athlete=None,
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
            mapped_athlete = _map_from_matched_team(
                full_name, team_name, mapped_team.club_name
            )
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


def _handle_usabracketing_events(
    roster_map: dict[str, club_util.ClubInfo],
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    mapped_athletes: dict[str, dict[str, club_util.MappedAthlete]],
) -> None:
    events = usabracketing.get_events()
    for event in events:
        _handle_usabracketing_event(event, roster_map, mapped_teams, mapped_athletes)


def main() -> None:
    rosters = club_util.load_rosters()
    roster_map = {club_info.club_name: club_info for club_info in rosters}
    if len(roster_map) != len(rosters):
        raise ValueError("Duplicate club name")

    mapped_teams = club_util.load_mapped_teams()
    mapped_athletes = club_util.load_mapped_athletes()

    _handle_flowrestling_events(roster_map, mapped_teams, mapped_athletes)
    _handle_usabracketing_events(roster_map, mapped_teams, mapped_athletes)

    # TODO: _report_unmatched()

    club_util.save_mapped_athletes(mapped_athletes)


if __name__ == "__main__":
    main()
