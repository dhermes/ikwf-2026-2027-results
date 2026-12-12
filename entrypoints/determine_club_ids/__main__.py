import bs4
import requests

import club_util


def main() -> None:
    session = requests.Session()

    # NOTE: To determine the club IDs, visit https://www.ikwf.org/showClub.php
    #       and go through all of the `<option>` values in the
    #       `<select name="club_id">`.
    response = session.get(
        "https://www.ikwf.org/showClub.php",
        headers={"User-Agent": "Mozilla/5.0"},
        allow_redirects=False,
    )
    if response.status_code != 200:
        raise ValueError("Request failed", response.status_code)

    content_type = response.headers.get("Content-Type")
    if content_type != "text/html; charset=UTF-8":
        raise ValueError("Unexpected content type", content_type)

    html = response.content
    soup = bs4.BeautifulSoup(html, features="html.parser")

    all_select = soup.find_all("select")
    if len(all_select) != 1:
        raise ValueError("Expected exactly one <select>")

    (select,) = all_select
    all_option = select.find_all("option")

    club_ids: list[int] = []
    for option in all_option:
        option_value = option["value"]
        if option_value == "":
            continue

        club_id = int(option_value)
        club_ids.append(club_id)

    club_util.save_club_ids(club_ids)


if __name__ == "__main__":
    main()
