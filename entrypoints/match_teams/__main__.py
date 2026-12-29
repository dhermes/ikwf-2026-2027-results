import club_util
import flowrestling
import usabracketing

_OUT_OF_STATE = {
    "b.a.m. training center": "Wisconsin",
    "brickfactory": "Indiana",
    "bulldog wc (crown point)": "Indiana",
    "chesterton wrestling club": "Indiana",
    "collierville wrestling club": "Tennessee",
    "contenders wrestling academy": "Indiana",
    "festus youth wrestling club": "Missouri",
    "fort zumwalt wrestling": "Missouri",
    "francis howell junior vikings": "Missouri",
    "hannibal wrestling club": "Missouri",
    "howe wrestling club": "Indiana",
    "howe wrestling school": "Indiana",
    "indiana outlaws": "Indiana",
    "kenosha christian life": "Wisconsin",
    "king select-mo": "Missouri",
    "maurer coughlin wrestling club": "Indiana",
    "north scott wrestling club": "Iowa",
    "region wrestling academy - indiana": "Indiana",
    "region wrestling academy": "Indiana",
    "reitz wrestling club": "Indiana",
    "rhyno academy of wrestling": "Indiana",
    "stl warrior": "Missouri",
    "toss em up - wisconsin": "Wisconsin",
    "union county wrestling club": "Kentucky",
    "vincennes grapplers": "Indiana",
    "zumwalt wrestling club": "Missouri",
}
_CUSTOM_MATCHES = {
    "amboy clipper wrestling club": "clipper wrestling club",
    "back yard brawlers mw": "backyard brawlers midwest wc",
    "barrington broncos wrestling c": "barrington broncos wrestling club",
    "beat the streets - austin": "beat the streets chicago-austin",
    "beat the streets - midway": "beat the streets chicago-midway",
    "beat the streets austin": "beat the streets chicago-austin",
    "beat the streets chicago - avondale": "beat the streets chicago-avondale",
    "beat the streets chicago-midwa": "beat the streets chicago-midway",
    "beat the streets midway": "beat the streets chicago-midway",
    "beat the streets roseland": "beat the streets chicago-roseland",
    "belvidere bandits": "belvidere bandits wrestling club",
    "bts roseland": "beat the streets chicago-roseland",
    "bts-roseland": "beat the streets chicago-roseland",
    "built by bruson": "built by brunson wrestling",
    "callan wrestling": "callan wrestling academy",
    "caravan": "caravan kids wrestling club",
    "coal city": "lil' coalers wrestling club",
    "dupec wrestling club": "du-pec wrestling club",
    "dupec": "du-pec wrestling club",
    "east saint louis wrestling club": "east st. louis wrestling club",
    "englewood livewire": "englewood live wire wrestling club",
    "epgywc": "el paso gridley youth wrestling club",
    "eptc / midway": "eptc midway wc",
    "fit and fight": "fit and fight gym wc",
    "frankfort gladiators": "frankfort gladiator wrestling",
    "frankfort square wildcats": "frankfort wildcats wrestling",
    "ge junior rams": "glenbard east junior rams wrestling club",
    "ggt": "greg gomez trained wrestling",
    "glenview junior titans": "junior titans wrestling",
    "grayslake wrestling club": "grayslake youth wrestling club",
    "greg gomez trained, ggt": "greg gomez trained wrestling",
    "greg gomez wrestling ggt": "greg gomez trained wrestling",
    "harrisburg bulldogs": "harrisburg junior bulldogs wrestling",
    "headlock wrestling": "headlock wrestling academy",
    "herrin tigers junior wrestling": "herrin tiger wrestling",
    "herrin tigers": "herrin tiger wrestling",
    "hf vikings rtc": "hf vikings wc",
    "highland bulldogs junior": "highland bulldog junior wrestling club",
    "highland junior bulldogs": "highland bulldog junior wrestling club",
    "hinsdale red devils wc": "hinsdale red devil wc",
    "huskies wrestling club": "huskie wrestling club",
    "iguanas wrestling club": "iguana athletics wrestling club",
    "impact wrestling academy": "impact wrestling academy, llc",
    "impact wrestling": "impact wrestling academy, llc",
    "jerseyville": "jersey junior panthers wrestling",
    "jrw jake reicin wrestling": "jrw wrestling",
    "junior bulldogs - riverside brookfield": "junior bulldog wrestling club",
    "junior bulldogs wrestling club": "junior bulldog wrestling club",
    "junior cougars wrestling club": "junior cougar wrestling club",
    "junior kahok wrestling": "junior kahoks-tribe fellowship",
    "junior kahoks": "junior kahoks-tribe fellowship",
    "junior titans (glenview)": "junior titans wrestling",
    "kaneland knights wc": "knights wrestling club",
    "kaneland knights wrestling club": "knights wrestling club",
    "lake zurich cubs wrestling clu": "lake zurich cubs wrestling club",
    "law lena area wrestlers": "the law wrestling club",
    "lawrence county wrestling club": "lawrence county wrestling club inc.",
    "leroy panther youth wrestling club": "panther youth wc",
    "leyden wolfpack": "wolfpak wrestling club",
    "li'l trojans wc": "li'l trojan wrestling club",
    "lil coalers wc": "lil' coalers wrestling club",
    "lil coalers": "lil' coalers wrestling club",
    "lil reapers wrestling club": "lil reaper wrestling club",
    "lil' trojan wrestling club": "li'l trojan wrestling club",
    "lincoln way wrestling club": "lincoln-way wrestling club",
    "lincoln way wrestling": "lincoln-way wrestling club",
    "lionheart": "lionheart intense wrestling",
    "litchfield wrestling foundation club": "litchfield wrestling club",
    "little reapers wrestling club": "lil reaper wrestling club",
    "lwwc": "lincoln-way wrestling club",
    "mahomet seymour youth club": "ms youth wrestling club",
    "mahomet seymour youth": "ms youth wrestling club",
    "mahomet wrestling club": "ms youth wrestling club",
    "mat rats": "mat rat wrestling club",
    "mattoon wrestling club": "mattoon youth wrestling club",
    "mustangs wc": "mustang wrestling club",
    "mustangs wrestling club": "mustang wrestling club",
    "n.y.a. junior rebels wc": "n.y.a junior rebels wrestling club",
    "nya junior rebels": "n.y.a junior rebels wrestling club",
    "o'fallon panthers": "o'fallon little panthers wc",
    "oak forest pd warriors": "oak forest park district warriors wrestling",
    "oak forest warriors": "oak forest park district warriors wrestling",
    "panthers powerhouse": "panther powerhouse wrestling",
    "petersburg wrestling club (central)": "petersburg wrestling club",
    "petersburg youth wrestling": "petersburg wrestling club",
    "pinckneyville powerhouse": "panther powerhouse wrestling",
    "prairie central": "prairie central youth wrestling",
    "psf wa": "psf wrestling academy",
    "red raiders": "red raiders wrestling team",
    "rolling meadows park district": "rolling meadows park district mustangs wrestling",
    "sabers wc": "saber wrestling club",
    "saint charles wrestling club": "st. charles wc",
    "shelbyville junior rams": "shelbyville junior wrestling rams",
    "sjo spartan youth wc": "sjo spartan ywc",
    "sjo wrestling club": "sjo spartan ywc",
    "southern il bulldogs": "southern illinois bulldogs wc",
    "st. charles east": "st. charles wc",
    "stanford olympia": "olympia wrestling club",
    "storm wresting club": "storm youth wrestling club",
    "streator bulldogs": "streator wrestling club",
    "the island city misfits": "the island city misfits elite wrestling",
    "tj trained clinton": "tj trained wc-clinton",
    "trevians wrestling club": "trevian wrestling club",
    "trevians": "trevian wrestling club",
    "triad wrestling club": "triad knights wrestling club",
    "vandalia junior vandals": "vandalia junior wrestling club",
    "vanguard legacy wrestling aca": "vanguard legacy wrestling academy",
    "w-l cardinals": "warrensburg-latham junior cardinals wrestling club",
    "woodstock cyclones wrestling": "woodstock cyclones wc",
    "young warriors wrestling acade": "granite city young warriors wrestling",
    "warrensburg-latham junior cardina": (
        "warrensburg-latham junior cardinals wrestling club"
    ),
    "westville": "westville youth wrestling",
    "wheeling wildcats": "wheeling wildcat wc",
}


def _normalize_part(name_part: str) -> str:
    if name_part in ("jr", "jr."):
        return "junior"

    if name_part in ("mt", "mt."):
        return "mount"

    if name_part == "&":
        return "and"

    if name_part in ("cl", "clu"):
        return "club"

    if name_part in ("wre", "wres", "wrestlin", "wrestlng"):
        return "wrestling"

    return name_part


def _normalize_name(team_name: str) -> str:
    normalized = team_name.lower()
    normalized = normalized.replace("`", "'")
    normalized = normalized.replace("\u2019", "'")
    normalized = normalized.replace("\xed", "i")
    parts = [_normalize_part(part) for part in normalized.split()]
    return " ".join(parts)


def _match_team_name(
    event_team_name: str, club_names: dict[str, str]
) -> tuple[str | None, str | None]:
    normalized = _normalize_name(event_team_name)
    if normalized in _OUT_OF_STATE:
        state = _OUT_OF_STATE[normalized]
        return None, f"Out of State - {state}"

    if normalized in club_names:
        return club_names[normalized], None

    if normalized in _CUSTOM_MATCHES:
        alternate_key = _CUSTOM_MATCHES[normalized]
        return club_names[alternate_key], None

    if normalized.endswith(" wc"):
        without_wc = normalized[:-3]
        alternate_key = f"{without_wc} wrestling club"
        if alternate_key in club_names:
            return club_names[alternate_key], None

        alternate_key = f"{without_wc} wrestling"
        if alternate_key in club_names:
            return club_names[alternate_key], None

    if normalized.endswith(" wrestling"):
        alternate_key = f"{normalized} club"
        if alternate_key in club_names:
            return club_names[alternate_key], None

        alternate_key = f"{normalized} team"
        if alternate_key in club_names:
            return club_names[alternate_key], None

    if normalized.endswith(" club"):
        without_club = normalized[:-5]
        alternate_key = f"{without_club} wrestling club"
        if alternate_key in club_names:
            return club_names[alternate_key], None

    if normalized.endswith(" wrestling club"):
        without_wrestling_club = normalized[:-15]
        alternate_key = f"{without_wrestling_club} wrestling"
        if alternate_key in club_names:
            return club_names[alternate_key], None

        alternate_key = f"{without_wrestling_club} wc"
        if alternate_key in club_names:
            return club_names[alternate_key], None

    if normalized.endswith(" - male"):
        alternate_key = normalized[:-7]
        if alternate_key in club_names:
            return club_names[alternate_key], None

    alternate_key = f"{normalized} wrestling"
    if alternate_key in club_names:
        return club_names[alternate_key], None

    alternate_key = f"{normalized} wrestling club"
    if alternate_key in club_names:
        return club_names[alternate_key], None

    alternate_key = f"{normalized} wrestling academy"
    if alternate_key in club_names:
        return club_names[alternate_key], None

    alternate_key = f"{normalized} wc"
    if alternate_key in club_names:
        return club_names[alternate_key], None

    return None, None


def _handle_flowrestling_event(
    event: flowrestling.Event,
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]],
    club_names: dict[str, str],
) -> None:
    event_id = event.event_id
    prefixed_event_id = f"flowrestling::{event_id}"
    if prefixed_event_id not in mapped_teams:
        mapped_teams[prefixed_event_id] = {}

    all_participants = flowrestling.load_all_participants(event_id)
    team_names_set: set[str] = set()
    for participant in all_participants:
        team_name = participant.team_name
        if team_name is not None:
            team_names_set.add(team_name)

    team_names = sorted(team_names_set, key=_normalize_name)
    event_mapped_teams = mapped_teams[prefixed_event_id]
    for team_name in team_names:
        existing = event_mapped_teams.get(team_name)
        if existing is not None and not existing.match_needed():
            continue

        club_name, unmatched_reason = _match_team_name(team_name, club_names)
        mapped_team = club_util.MappedTeam(
            event_team_name=team_name,
            club_name=club_name,
            unmatched_reason=unmatched_reason,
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
    if prefixed_event_id not in mapped_teams:
        mapped_teams[prefixed_event_id] = {}

    all_participants = usabracketing.load_all_participants(event_id)
    team_names_map: dict[str, str | None] = {}
    for athlete_weight in all_participants:
        if athlete_weight.team == "":
            continue
        team_state = athlete_weight.team_state
        if athlete_weight.team not in team_names_map:
            team_names_map[athlete_weight.team] = team_state

        if team_names_map[athlete_weight.team] != team_state:
            raise ValueError(
                "Same team has duplicate state",
                athlete_weight.team,
                team_state,
                team_names_map[athlete_weight.team],
            )

    team_names = sorted(team_names_map.keys(), key=_normalize_name)
    event_mapped_teams = mapped_teams[prefixed_event_id]
    for team_name in team_names:
        team_state = team_names_map[team_name]
        existing = event_mapped_teams.get(team_name)
        if existing is not None and not existing.match_needed():
            continue

        club_name, unmatched_reason = _match_team_name(team_name, club_names)
        if (
            club_name is None
            and unmatched_reason is None
            and team_state not in (None, "Illinois")
        ):
            unmatched_reason = f"Out of State - {team_state}"

        mapped_team = club_util.MappedTeam(
            event_team_name=team_name,
            club_name=club_name,
            unmatched_reason=unmatched_reason,
        )

        event_mapped_teams[team_name] = mapped_team

    mapped_teams[prefixed_event_id] = event_mapped_teams


def _handle_usabracketing_events(
    mapped_teams: dict[str, dict[str, club_util.MappedTeam]], club_names: dict[str, str]
) -> None:
    events = usabracketing.get_events()
    for event in events:
        _handle_usabracketing_event(event, mapped_teams, club_names)


def _report_unmatched(mapped_teams: dict[str, dict[str, club_util.MappedTeam]]) -> None:
    for event_id, event_mapped_teams in mapped_teams.items():
        for mapped_team in event_mapped_teams.values():
            if not mapped_team.match_needed():
                continue

            print(f"Unmatched: {mapped_team.event_team_name} ({event_id})")


def main() -> None:
    mapped_teams = club_util.load_mapped_teams()
    rosters = club_util.load_rosters()
    club_names = {
        _normalize_name(club_info.club_name): club_info.club_name
        for club_info in rosters
    }

    _handle_flowrestling_events(mapped_teams, club_names)
    _handle_usabracketing_events(mapped_teams, club_names)

    _report_unmatched(mapped_teams)

    club_util.save_mapped_teams(mapped_teams)


if __name__ == "__main__":
    main()
