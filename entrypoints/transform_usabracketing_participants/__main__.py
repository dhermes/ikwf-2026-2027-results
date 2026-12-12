import usabracketing


def main() -> None:
    events = usabracketing.get_events()
    for event in events:
        usabracketing.transform_all_participants(event)


if __name__ == "__main__":
    main()
