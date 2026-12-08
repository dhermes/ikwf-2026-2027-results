import requests

import flowrestling


def main() -> None:
    session = requests.Session()
    events_map = flowrestling.get_events()
    for event_id, event_date in events_map.items():
        flowrestling.save_all_participants(session, event_id, event_date)


if __name__ == "__main__":
    main()
