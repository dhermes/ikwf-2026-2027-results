import bracket_util
import record_util


def main() -> None:
    joined_results = bracket_util.load_joined_results()
    record_by_usaw: dict[str, record_util.Records] = {}
    for joined_result in joined_results:
        record_util.add_result(
            record_by_usaw,
            joined_result.division,
            joined_result.winner_usaw_number,
            win=True,
            win_type=joined_result.win_type,
        )
        record_util.add_result(
            record_by_usaw,
            joined_result.division,
            joined_result.loser_usaw_number,
            win=False,
            win_type=joined_result.win_type,
        )

    record_util.save_records(record_by_usaw)


if __name__ == "__main__":
    main()
