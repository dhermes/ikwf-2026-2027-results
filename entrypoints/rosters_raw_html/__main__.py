import pathlib

import requests

import club_util

_HERE = pathlib.Path(__file__).resolve().parent
_ROOT = _HERE.parent.parent


def main() -> None:
    club_ids = club_util.load_club_ids()
    session = requests.Session()
    roster_directory = _ROOT / "_raw-data" / "ikwf-rosters"

    # NOTE: Ensure we delete all HTML files first so we can detect **REMOVAL**
    #       of any club IDs (unlikely).
    for html_file in roster_directory.glob("*.html"):
        html_file.unlink()

    total = len(club_ids)
    for i, club_id in enumerate(club_ids):
        filename = roster_directory / f"{club_id}.html"
        url = (
            f"https://www.ikwf.org/showClub.php?cStatus=1&"
            f"club_id={club_id}&submit=View+Roster"
        )
        response = session.get(
            url, headers={"User-Agent": "Mozilla/5.0"}, allow_redirects=False
        )
        if response.status_code != 200:
            raise NotImplementedError(response.status_code)

        content = response.content
        with open(filename, "wb") as file_obj:
            file_obj.write(content)

        print(f"Done with {club_id} ({i + 1} / {total})")


if __name__ == "__main__":
    main()
