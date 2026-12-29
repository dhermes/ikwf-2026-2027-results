import bracket_util
import club_util
import weight_util

_ROSTER_SKIP = "[ATHLETE]: No longer on a roster"


def main() -> None:
    male_female = club_util.load_male_female()
    joined_results = bracket_util.load_joined_results()

    wrestler_info_by_usaw: dict[str, weight_util.MapWrestlerInfo] = {}
    for joined_result in joined_results:
        if joined_result.winner_ikwf_team_name != _ROSTER_SKIP:
            weight_util.add_weigh_in(
                wrestler_info_by_usaw,
                joined_result.event_date,
                joined_result.winner_usaw_number,
                joined_result.winner_weight,
                joined_result.winner_ikwf_age,
                male_female=male_female,
            )
        if joined_result.loser_ikwf_team_name != _ROSTER_SKIP:
            weight_util.add_weigh_in(
                wrestler_info_by_usaw,
                joined_result.event_date,
                joined_result.loser_usaw_number,
                joined_result.loser_weight,
                joined_result.loser_ikwf_age,
                male_female=male_female,
            )

    weight_util.save_wrestler_info(wrestler_info_by_usaw)


if __name__ == "__main__":
    main()
