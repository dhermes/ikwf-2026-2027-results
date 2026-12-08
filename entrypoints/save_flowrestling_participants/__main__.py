import requests

import flowrestling


def main() -> None:
    session = requests.Session()
    events_map = flowrestling.get_events()
    for event_id in events_map:
        flowrestling.save_all_participants(session, event_id)


if __name__ == "__main__":
    main()
