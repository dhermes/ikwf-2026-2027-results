import decimal

import bracket_util
import club_util
import flowrestling
import usabracketing

_OUT_OF_STATE = {
    "Alber Athletics Wrestling Club": {
        "cole lewis": "Wisconsin",
        "ellie treuthardt": "Wisconsin",
    },
    "Purler Athletic Center WC": {
        "waylon koester": "Missouri",
        "weston koester": "Missouri",
    },
    "Toss Em Up Wrestling Academy": {
        "ariel woods": "Wisconsin",
        "delbert keffer": "Wisconsin",
    },
}
_CUSTOM_MATCHES = {
    "oliver derhake": "oliver d erhake",
    "jaxton durbin": "jaxton durbon",
    "keatonkeaton lauer": "keaton lauer",
    "jhordynjhordyn kulasza": "jhordyn kulasza",
    "aurieaurie muyleart": "aurie muyleart",
    "claudian gregory": "claud gregory",
    "audry cryder": "audrey cryder",
    "jeremy creasy": "jeremy creasey",
    "oscar aparicio guerrero": "oscar guerrero",
    "aaron deavila": "aaron de avila",
    "abdal mahmoud": "abood mahmoud",
    "ada jaber": "adam jaber",
    "adam christensen": "aj christensen",
    "addie lam": "adaline lam",
    "adilyn parino": "adilynn parino",
    "adolfo paniagua": "adolfo alfredo paniagua hernandez",
    "ahniya harris": "ah niya harris",
    "aiden owens": "aiden r owens",
    "aiston mollett": "aistona mollett",
    "aldar uscheev": "alder uscheev",
    "alex long merideth": "alex long meredith",
    "alyse sp sparacino": "alyse sparacino",
    "alyse sparacino": "alyse sparcino",
    "andie anderson": "fancy anderson",
    "anthony aj licciardi": "anthony liccardi",
    "anthony dicristina": "anthony di cristina",
    "anthony holman": "anthonyanthony holman",
    "anthony losurdo": "anthony lorusdo",
    "apollo sanchez berumen": "apollo sanchez",
    "ariana valle": "ari valle",
    "arlo engelman": "arlo engelmann",
    "arturo ramirez": "aj ramirez",
    "atticus whittingotn": "atticus whittington",
    "austin curlott": "austin curlot",
    "austin paulson may": "austin paulson",
    "axel miller": "axle miller",
    "barsbek asan": "barabek asan",
    "beckett mckay": "beckett makay",
    "benjaman madema": "benjamin medema",
    "bentley ayres": "bentley ayers",
    "bentley frederick": "bentley fredrick",
    "blake borus": "blake brous",
    "blakley richards": "blakely richards",
    "brady fitzgerald": "brady fitzgerlad",
    "bransyn von behren": "bransyn vonbehren",
    "brant kratchovil": "brant kratochvil",
    "breckan tanner": "brecken tanner",
    "brennan reynolds": "brennen reynolds",
    "brooklyn sharwarko": "brookyln sharwarko",
    "byrce muniz": "bryce muniz",
    "cal thonpson": "cal thompson",
    "cam fitzgerald": "camden fitzgerald",
    "cam fitzgerlad": "camden fitzgerald",
    "camila s rodriguez": "camila rodriguez",
    "carlos jr lopez": "carlos lopez jr",
    "castiel trumpy": "cas trumpy",
    "charlie buche": "charles buche iii",
    "chase amorn vichet": "chase amorn",
    "chip foertsch": "christopher foertsch",
    "christopher dublinski": "christopher duke dublinski",
    "christpher dejesus": "christopher de jesus",
    "cj hooker": "christian hooker",
    "cleotha spearman lll": "cleotha spearmann iii",
    "colt bebout": "coltcolt bebout",
    "cooper alger": "cooper alger scott",
    "cooper whiting": "copper whiting",
    "cuauhtemoc zarate": "cuauhtemoc temo zarate",
    "danielle wilson": "danni wilson",
    "darius jr thomas": "darius thomas",
    "darren washington jr": "darren dj washington",
    "darvin lu": "guanda darvin lu",
    "dexter zbinden": "dexter zbiden",
    "diarrmaid mcguire": "diarmaid mcguire",
    "dom thomas": "dominic thomas",
    "domenico damato gonzalez": "domenico damato",
    "dominic di cristina": "dominic dicristina",
    "dominic hight": "dominick hight",
    "drayn stanley": "drasyn stanley",
    "dyl abbs": "dylan abbs",
    "dylan cuautle": "dylan cauatle",
    "edward bailey": "edward baley",
    "elijah fay": "eli fay",
    "ellenore hast": "elenora hast",
    "elliot collins": "elliott collins",
    "elliott weiler": "elliot weiler",
    "emmett corwim": "emmett corwin",
    "ephraim mcwilliams": "epharaim mcwilliams",
    "ernest pescatore": "ernest ernie pescatore",
    "evan valdes": "evan valdez",
    "evan vanovermeiren": "evan van overmeiren",
    "everardo cortez": "everado cortez",
    "everett james saks": "everett saks",
    "everetteverett ryan": "everett ryan",
    "finn porritt": "finnigan porritt",
    "francesca graves": "fran graves",
    "francisco passini": "francisco passini de oliveira",
    "gabby garza": "gabriella garza",
    "gaetano gy weaver": "gy weaver",
    "garrett smith": "garret smith",
    "george dominguez": "george domingez",
    "gieger logan": "logan gieger",
    "gio bolognini": "giovanni bolognini",
    "gio hernandez": "giovanni hernandez",
    "giovanni chuqui": "johnny chuqui",
    "hawkins resczenzki": "hawkins resczenski",
    "hilal saleem": "hilal nafisa saleem",
    "hiro hongmoungkoune": "hiro hongmoungkhoune",
    "iacovos christou": "jack christou",
    "ioanna kokkinos": "ioanna jojo kokkinos",
    "isabel rain mendoza": "rain mendoza",
    "isabelle scoggins": "izzy scroggins",
    "isaiah henderson": "isaish henderson",
    "israel abitua callahan": "israel abitua",
    "issac moore": "isaac moore",
    "james wolniakowski": "james jj wolniakowski",
    "jario casillas": "jairo casillas",
    "jax flynn": "jaxen flynn",
    "jaxon spies": "jaxson spies",
    "jaxton trumpy": "jax trumpy",
    "jayden spiotto": "jayden spiotti",
    "jeffrey nevinger": "jeffery kyler nevinger",
    "jhovani moore": "jhovany moore",
    "john everson gruben": "everson gruben",
    "john jp pieper": "john pieper",
    "john leo drabeck": "john drabeck",
    "jordy degreef": "jordan degreef",
    "joseph mckay": "joseph jj mckay",
    "joseph s h abbed": "joseph abbed",
    "joseph wright": "joseph a wright",
    "joshua hellmann": "joshua hellman",
    "julianne wilson": "julianne bella wilson",
    "kaeden millergreen": "kaeden miller green",
    "kaiden dunkel": "kaiden gunkel",
    "kainan consdine": "kainan considine",
    "kalani jenkins refund": "kalani jenkins",
    "kam jackson": "kameron jackson",
    "kamdym mickley": "kamdyn mickley",
    "kane harris": "kano harris",
    "kb logue": "killian kb logue",
    "keaton river burns": "keaton rivers burns",
    "kenzie reynolds": "makenzie reynolds",
    "kevin k kowalski": "kevin kowalski",
    "kimberly massaro loza": "kimberly masarro loza",
    "kingston j smith": "kingston smith",
    "knox heidrich": "knox heidreich",
    "koen coker cameron": "koen cameron",
    "krew marrello": "krew marello",
    "kris mallinder": "kristopher mallinder",
    "lane hensleynot beg psf": "lane hensley",
    "larson murchie": "lars murchie",
    "leo drabeck": "john drabeck",
    "leo smith": "leonard smith",
    "leonardo perez pena": "leonardo perez",
    "leonidas leo christou": "leonidas christou",
    "levy mann": "levyathan mann",
    "liam amedio": "liam amedeo",
    "liam gallagher": "william gallagher",
    "liam ramirez perez": "liam ramirez",
    "lilian white": "lillian white",
    "lilian wilhelmi": "lillian wilhelmi",
    "lilianna perez": "liliana perez",
    "lillian hartwig": "lily hartwig",
    "lillian trost": "lily trost",
    "logan santacaterina": "logan santacantarina",
    "louai s sulieman": "louai suleiman",
    "louis beeger": "louis berger",
    "luciana olszta": "lucy olszta",
    "luis corey": "louie corey",
    "luis hernandez": "louis hernandez",
    "luna pineda": "luna pinedo",
    "luna simpson garcia": "luna enrjie simpson garcia",
    "mack mowinski": "cormack mowinski",
    "macsen reaver": "mac reaver",
    "maddie ball": "madelin ball",
    "madelynn dicristina": "madelynn di cristina",
    "maliek heath": "maleik heath jr",
    "marshal avsec": "marshall avsec",
    "martin groark": "martin mj groark",
    "marty mj groark": "martin groark",
    "matteo avila": "mateo avila",
    "mavrick chapman": "maverick chapman",
    "mavrick mcgee": "maverick mcgee",
    "max nickiele": "max nickele",
    "maximilano casillas": "maximiliano casillas",
    "maximus drako munoz": "maximus munoz",
    "melo mendoza": "patrick ramelo mendoza",
    "miaysha mayberry": "mi aysha mayberry",
    "michael de avila": "michael deavila",
    "michael dublinski": "michael drey dublinski",
    "michael duddleston": "mac duddleston",
    "michael jr giandonato": "michael giandonato jr",
    "michaelangelo estrada": "michealangelo estrada",
    "miguel rosas meza": "miguel rosas",
    "mike o oconnor": "michael oconnor",
    "mikey locke": "mike4y locke",
    "miliyah white": "mi liyah white",
    "nath abbs": "nathan abbs",
    "nathea vazquez crumb": "nathea crumb",
    "neo negron": "nehemiah negron",
    "nolan rodriguez": "nolan rodriquez",
    "nova enriguez": "nova enriquez",
    "olivia lam": "olivia grace lam",
    "pamela salazar": "pamella salazar",
    "patrick barzso": "patrick barzo",
    "patrick ramelo mendoza": "patrickmelo mendoza",
    "paul davies": "ryland paul davies",
    "peter willis": "peter pj willis",
    "peyton register geshwilm": "peyton geshwilm",
    "ren david": "rennan david",
    "ricky olstza jr": "ricky olszta jr",
    "robert chada": "robert chanda",
    "robert mckimson": "robert rj mckimson",
    "rozae benavidez": "rozae benavides",
    "salvatore portera": "sal portera",
    "samara harris": "samarasamara harris",
    "savannah grace harding perkins": "savannah perkins",
    "selin turkmen bontly": "selin turkmen bontley",
    "taliegha taylor": "taleigha taylor",
    "tate ramsey": "tatum ramsey",
    "terrel hinton": "terrell hinton",
    "thomas van tilburg": "thomas vantilburg",
    "timmy j goodwin": "timmy goodwin",
    "timur suyunov": "timur suiunov",
    "tj montgomery": "thomas montgomery",
    "trenton valdes": "trenton valdez",
    "triniti brown": "trinity brown",
    "trinity grace larsen": "trinitygrace larsen",
    "tristan atkins lawrence co": "tristan atkins",
    "tristian clair": "triastian clair",
    "tyler jones": "tylertyler jones",
    "vasili palazzolo": "vasilios palazzolo",
    "veda daughenbaugh": "veda daughenbauh",
    "victor wyttenbach": "victor levi wyttenbach",
    "vince bucaro": "vincent bucaro",
    "william fitzgerald": "will fitzgerlad",
    "william will shemberger": "william shemberger",
    "woodrow cipolla": "woody cipolla",
    "wyatt witvoet": "wyattt witvoet",
    "x chitl fortiz": "xochitl fortiz",
    "xaelyn hast": "xaelynn hast",
    "yesiela robles": "yiesela robles",
    "zac laga": "zachary laga",
    "zep pfanz": "zeppelin pfanz",
}


def _normalize_name(athlete_name: str) -> str:
    normalized = athlete_name.lower()
    normalized = normalized.replace("`", "")
    normalized = normalized.replace("\u2019", "")
    normalized = normalized.replace("?", "")
    normalized = normalized.replace("'", "")
    normalized = normalized.replace("(", "")
    normalized = normalized.replace(")", "")
    normalized = normalized.replace(".", "")
    normalized = normalized.replace(",", "")
    normalized = normalized.replace("-", " ")
    normalized = normalized.replace("/", " ")
    normalized = normalized.replace("\xe9", "e")
    parts = normalized.split()
    return " ".join(parts)


def _expand_part(part: str) -> str:
    if part == "addi":
        return "addison"

    if part in ("xander", "alex"):
        return "alexander"

    if part in ("drew", "andy"):
        return "andrew"

    if part == "tony":
        return "anthony"

    if part == "archie":
        return "archer"

    if part in ("gus", "augie", "auggie", "augustus", "augustine"):
        return "august"

    if part in ("ben", "benny"):
        return "benjamin"

    if part == "bently":
        return "bentley"

    if part == "cam":
        return "cameron"

    if part in ("chuck", "charlie", "charley"):
        return "charles"

    if part == "chris":
        return "christopher"

    if part == "collin":
        return "colin"

    if part in ("colton", "coltin", "colten"):
        return "colt"

    if part == "damien":
        return "damian"

    if part in ("dan", "danny"):
        return "daniel"

    if part in ("doug", "dougie", "douglass"):
        return "douglas"

    if part in ("elijah",):
        return "eli"

    if part in ("finnegan", "fin", "finley"):
        return "finn"

    if part in ("francis", "franky", "frankie", "francesco"):
        return "frank"

    if part in ("frederick", "freddie"):
        return "fred"

    if part == "gabe":
        return "gabriel"

    if part in ("grey", "gray", "greyson"):
        return "grayson"

    if part in ("gregory", "gregorio"):
        return "greg"

    if part == "bella":
        return "isabella"

    if part == "jackson":
        return "jack"

    if part == "jacob":
        return "jake"

    if part in ("jim", "jimmy"):
        return "james"

    if part in ("jeff", "jeffery"):
        return "jeffrey"

    if part in ("jon", "john", "johnny", "jonathon", "johnathan", "johnathon"):
        return "jonathan"

    if part in ("joe", "joey"):
        return "joseph"

    if part == "josh":
        return "joshua"

    if part in ("katherine", "katharine", "katie"):
        return "kate"

    if part in ("leonardo", "leonello", "leonidas"):
        return "leo"

    if part in ("lou", "louie"):
        return "louis"

    if part == "luke":
        return "lucas"

    if part == "maddie":
        return "madeline"

    if part == "marty":
        return "martin"

    if part in ("max", "maximus"):
        return "maxwell"

    if part in ("mike", "mikey"):
        return "michael"

    if part == "mick":
        return "mickey"

    if part in ("nate", "nathen"):
        return "nathan"

    if part in ("nico", "nick", "nikolas"):
        return "nicholas"

    if part in ("bob", "bobby", "rob", "robby"):
        return "robert"

    if part in ("sam", "sammy"):
        return "samuel"

    if part == "scotty":
        return "scott"

    if part in ("steve", "stephan"):
        return "stephen"

    if part in ("theo", "teddy"):
        return "theodore"

    if part in ("tom", "tommy"):
        return "thomas"

    if part in ("tim", "timmy"):
        return "timothy"

    if part in ("vinny", "vin", "vince"):
        return "vincent"

    if part in ("weston", "wesley"):
        return "wes"

    if part in ("bill", "billy", "will"):
        return "william"

    if part in ("zach", "zack", "zackary", "zachery"):
        return "zachary"

    return part


def _expand_short(normalized_name: str) -> str:
    parts = [_expand_part(part) for part in normalized_name.split()]
    return " ".join(parts)


def _name_matches(normalized_name1: str, normalized_name2: str) -> bool:
    if normalized_name1 == normalized_name2:
        return True

    if _CUSTOM_MATCHES.get(normalized_name1) == normalized_name2:
        return True

    if normalized_name1 == _CUSTOM_MATCHES.get(normalized_name2):
        return True

    if normalized_name1 == f"{normalized_name2} jr":
        return True

    if f"{normalized_name1} jr" == normalized_name2:
        return True

    if normalized_name1 == f"{normalized_name2} ii":
        return True

    if f"{normalized_name1} ii" == normalized_name2:
        return True

    if normalized_name1 == f"{normalized_name2} ll":
        return True

    if f"{normalized_name1} ll" == normalized_name2:
        return True

    if normalized_name1 == f"{normalized_name2} iii":
        return True

    if f"{normalized_name1} iii" == normalized_name2:
        return True

    if normalized_name1 == f"{normalized_name2} iv":
        return True

    if f"{normalized_name1} iv" == normalized_name2:
        return True

    if normalized_name1 == f"{normalized_name2} v":
        return True

    if f"{normalized_name1} v" == normalized_name2:
        return True

    return _expand_short(normalized_name1) == _expand_short(normalized_name2)


def _match_athletes(
    normalized: str, athletes: list[club_util.Athlete]
) -> list[club_util.Athlete]:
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
    *,
    weight: decimal.Decimal | None = None,
) -> club_util.MappedAthlete:
    club_out_of_state = _OUT_OF_STATE.get(club_info.club_name, {})
    normalized = _normalize_name(event_athlete_name)
    if normalized in club_out_of_state:
        wrong_state = club_out_of_state[normalized]
        return club_util.MappedAthlete(
            event_athlete_name=event_athlete_name,
            event_team_name=event_team_name,
            club_name=club_info.club_name,
            weight=weight,
            athlete=None,
            unmatched_reason=f"[ATHLETE]: Out of State - {wrong_state}",
        )

    matched = _match_athletes(normalized, club_info.athletes)
    if len(matched) == 0:
        club_athlete = None
    elif len(matched) == 1:
        athlete = matched[0]
        club_athlete = club_util.ClubAthlete.from_athlete(club_info, athlete)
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
        weight=weight,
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
        participant_key = participant.key()
        existing = event_mapped_athletes.get(participant_key)
        if existing is not None and not existing.match_needed():
            continue

        if full_name == "Forfeit":
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                weight=None,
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
            mapped_athlete = _map_from_matched_team(
                full_name, team_name, club_info, weight=participant.actual_weight
            )
        elif mapped_team.unmatched_reason is not None:
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                weight=participant.actual_weight,
                athlete=None,
                unmatched_reason=f"[TEAM]: {mapped_team.unmatched_reason}",
            )
        else:
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                weight=participant.actual_weight,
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
        participant_key = bracket_util.get_participant_key(
            full_name=full_name, team_name=team_name
        )
        existing = event_mapped_athletes.get(participant_key)
        if existing is not None and not existing.match_needed():
            continue

        if team_name == "":
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                weight=athlete_weight.weight,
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
            mapped_athlete = _map_from_matched_team(
                full_name, team_name, club_info, weight=athlete_weight.weight
            )
        elif mapped_team.unmatched_reason is not None:
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                weight=athlete_weight.weight,
                athlete=None,
                unmatched_reason=f"[TEAM]: {mapped_team.unmatched_reason}",
            )
        else:
            mapped_athlete = club_util.MappedAthlete(
                event_athlete_name=full_name,
                event_team_name=team_name,
                club_name=None,
                weight=athlete_weight.weight,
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
