import usabracketing


def main() -> None:
    login_info = usabracketing.get_login_info()

    events = usabracketing.get_events()
    for event in events:
        usabracketing.save_result_html(event, login_info)


if __name__ == "__main__":
    main()
