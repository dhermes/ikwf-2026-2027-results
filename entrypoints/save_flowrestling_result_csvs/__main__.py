import requests

import flowrestling


def main() -> None:
    session = requests.Session()
    events = flowrestling.get_events()
    for event in events:
        flowrestling.save_results_csv(session, event.event_id)


if __name__ == "__main__":
    main()
