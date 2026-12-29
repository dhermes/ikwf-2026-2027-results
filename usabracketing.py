import datetime
import decimal
import enum
import json
import os
import pathlib
import time
import urllib.parse
from collections.abc import Callable

import bs4
import pydantic
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC  # noqa: N812
from selenium.webdriver.support.ui import Select, WebDriverWait

import bracket_util

_HERE = pathlib.Path(__file__).resolve().parent
_WAIT_TIME = 3
_LONG_CONTENT_WAIT_TIME = 15
_ENV_USERNAME = "USA_BRACKETING_USERNAME"
_ENV_PASSWORD = "USA_BRACKETING_PASSWORD"
_P_STYLE_DIVISION = "margin-top: 10px; font-weight: bold;"
_P_STYLE_ROUND_OR_BRACKET = "margin-top: 5px; font-weight: bold;"
_ALLOWED_TEAM_EXTRA = {
    "CA": "California",
    "IL": "Illinois",
    "IL - Male": "Illinois",
    "IN": "Indiana",
    "IN - Male": "Indiana",
    "KY": "Kentucky",
    "MO": "Missouri",
    "MO - Female": "Missouri",
    "TN": "Tennessee",
    "VA": "Virginia",
    "WI": "Wisconsin",
    "WI - Male": "Wisconsin",
}
_MATCH_RESULT_TYPES = (
    "Dec.",
    "SV",
    "TB",
    "Ult. Tie Br.",
    "Maj.",
    "T.F.",
    "F.",
    "F.-SV",
)
_NO_RESULT_RESULT_TYPES = (
    "Rule",
    "vs.",
    "WIN",
    "For.",
    "Inj.",
    "Def.",
    "Disq.",
)
_ALL_RESULT_TYPES = _MATCH_RESULT_TYPES + _NO_RESULT_RESULT_TYPES
_WEIGHTS_HEADERS1 = (
    "First Name",
    "Last Name",
    "Team",
    "Divisions",
    "Weights",
    "Actual Weight",
)
_WEIGHTS_HEADERS2 = (
    "",  # Heart emoji
    "First Name",
    "Last Name",
    "Team",
    "Divisions",
    "Weights",
    "Actual Weight",
    "Skill",
    "Grade",
)
_WEIGHTS_HEADERS3 = (
    "",  # Heart emoji
    "First Name",
    "Last Name",
    "Team",
    "Divisions",
    "Weights",
    "Skill",
    "State",
)
_WEIGHTS_HEADERS4 = (
    "",  # Heart emoji
    "First Name",
    "Last Name",
    "Team",
    "Divisions",
    "Weights",
    "Actual Weight",
)
_WEIGHTS_HEADERS5 = (
    "",  # Heart emoji
    "First Name",
    "Last Name",
    "Team",
    "Divisions",
    "Weights",
    "Actual Weight",
    "Skill",
)
_WEIGHTS_HEADERS6 = (
    "",  # Heart emoji
    "First Name",
    "Last Name",
    "Team",
    "Divisions",
    "Weights",
    "Actual Weight",
    "Grade",
)
_WEIGHTS_HEADERS7 = (
    "",  # Heart emoji
    "First Name",
    "Last Name",
    "Team",
    "Divisions",
    "Weights",
    "Skill",
)
_WEIGHTS_HEADERS8 = (
    "",  # Heart emoji
    "First Name",
    "Last Name",
    "Team",
    "Divisions",
    "Weights",
)


class _ForbidExtra(pydantic.BaseModel):
    model_config = pydantic.ConfigDict(
        extra="forbid", validate_by_name=True, validate_by_alias=True
    )


class Event(_ForbidExtra):
    event_id: str
    name: str
    event_date: datetime.date


def get_events() -> list[Event]:
    return [
        Event(
            event_id="4fa1b4ba-5f02-4899-bd38-56cde9a63cce",
            name="2026 EWC Beginners and Girls Tournament Sponsored by Koibito Poke",
            event_date="2026-12-05",
        ),
        Event(
            event_id="5452735b-da0a-448c-8800-8b3db9d89055",
            name="Southern Illinois Bulldogs Tot Bash",
            event_date="2026-12-05",
        ),
        Event(
            event_id="fe8065dc-b62b-489e-a265-d3783da92b18",
            name="Warrensburg-Latham Cardinal Cradle Classic / Tim Wittmer Memorial",
            event_date="2026-12-06",
        ),
        Event(
            event_id="a3492131-d6a4-4a2a-940d-dc5463639547",
            name="43rd Annual Bulls Wrestling Tournament",
            event_date="2026-12-06",
        ),
        Event(
            event_id="5b1c55e8-dc00-4e0a-a425-ef7103e8a644",
            name="Fox Lake Beginners Tournament",
            event_date="2026-12-06",
        ),
        Event(
            event_id="5d2c96c9-683e-4adc-bba2-92c8f6b1292d",
            name="Peoria Razorback Season Opener",
            event_date="2026-12-06",
        ),
        Event(
            event_id="4e4e9a9c-36cb-4aa1-8d45-1b5aac1cc18a",
            name="Capture The Eagle",
            event_date="2026-12-06",
        ),
        Event(
            event_id="9c6f682e-9d13-4c07-9d2f-1f2cc6ea9770",
            name="Railer Rumble",
            event_date="2026-12-06",
        ),
        Event(
            event_id="ead3e15d-232c-41d4-a3d9-9a75197b9ca1",
            name="Clash of the Titans",
            event_date="2026-12-06",
        ),
        Event(
            event_id="ae67bc73-062b-4590-8dfb-df5360628f3b",
            name="Murphysboro Beginners Bash",
            event_date="2026-12-12",
        ),
        Event(
            event_id="d085fdb6-04d1-459a-b57c-60b465bd4044",
            name="Steve Montez Beginner/Girls Open Tournament",
            event_date="2026-12-12",
        ),
        Event(
            event_id="1139be59-79de-4699-a0e7-b7477c78e70d",
            name="CICC Classic",
            event_date="2026-12-13",
        ),
        Event(
            event_id="82378d66-222a-43c5-8057-91ae2419425b",
            name="DOOM Wrestling Tournament",
            event_date="2026-12-13",
        ),
        Event(
            event_id="ae11141c-54ea-4f72-adbf-0f664c7a7084",
            name="Murphy Open",
            event_date="2026-12-13",
        ),
        Event(
            event_id="fd01baff-7c33-4578-9882-be55249fdf34",
            name="Wilbur Borrero Classic",
            event_date="2026-12-13",
        ),
        Event(
            event_id="0f74068f-9fd1-4376-b38a-5c6967be6efc",
            name="2026 Rocket Blast",
            event_date="2026-12-20",
        ),
        Event(
            event_id="0678c96b-aff6-43aa-9fb5-c401dfacfa65",
            name="309 Winter Classic",
            event_date="2026-12-20",
        ),
        Event(
            event_id="efacdc1b-4768-4903-a119-8aed72a92a15",
            name="Darby Pool",
            event_date="2026-12-20",
        ),
        Event(
            event_id="6f27f183-8fa3-4adc-aac3-6089a2090abc",
            name="Jr. Porter Invite",
            event_date="2026-12-20",
        ),
        Event(
            event_id="1300ceda-6cc6-413e-af22-24156c0e21db",
            name="Southern Illinois Bulldogs, Bulldog Brawl",
            event_date="2026-12-20",
        ),
        Event(
            event_id="952aa6bb-36d2-4c92-beb8-37a8002979c0",
            name="Spartan Beginner Tournament",
            event_date="2026-12-20",
        ),
        Event(
            event_id="da9f663c-d93c-4425-a725-93732bd1fb2c",
            name="Granite City Kids Holiday Classic",
            event_date="2026-12-27",
        ),
        Event(
            event_id="b1fa5dd4-4ba0-4b1d-ab94-5f263ca5d551",
            name="Junior Midlands",
            event_date="2026-12-28",
        ),
        Event(
            event_id="2bb0f7cb-37d4-471b-af5f-3181642285f2",
            name="Rockford Bad Boys & Girls Open",
            event_date="2026-12-28",
        ),
    ]


def _require_env(name: str) -> str:
    value = os.environ.get(name)
    if value is None:
        raise RuntimeError("Missing required environment variable", name)
    return value


class LoginInfo(_ForbidExtra):
    username: str
    password: str


def get_login_info() -> LoginInfo:
    username = _require_env(_ENV_USERNAME)
    password = _require_env(_ENV_PASSWORD)
    return LoginInfo(username=username, password=password)


def _login_website(driver: webdriver.Chrome, login_info: LoginInfo) -> None:
    # wait until the `login` input is present and visible
    login_input = WebDriverWait(driver, _WAIT_TIME).until(
        EC.visibility_of_element_located((By.ID, "login"))
    )
    # clear any existing text and type the username
    login_input.clear()
    time.sleep(0.05)
    login_input.send_keys(login_info.username)

    # wait until the `password` input is present and visible
    password_input = WebDriverWait(driver, _WAIT_TIME).until(
        EC.visibility_of_element_located((By.ID, "password"))
    )

    # clear any existing text and type the username
    password_input.clear()
    time.sleep(0.05)
    password_input.send_keys(login_info.password)
    time.sleep(0.05)

    # Click the log in button
    login_button = WebDriverWait(driver, _WAIT_TIME).until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Log in']"))
    )

    login_button.click()


def _get_event_name(driver: webdriver.Chrome, event_id: str) -> str:
    all_h1 = driver.find_elements(By.TAG_NAME, "h1")
    if len(all_h1) != 1:
        raise ValueError(f"Expected exactly 1 <h1>, found {len(all_h1)}")

    h1 = all_h1[0]

    anchors = h1.find_elements(By.TAG_NAME, "a")
    quoted_event_id = urllib.parse.quote(event_id)
    target_href = f"https://www.usabracketing.com/events/{quoted_event_id}"
    matches = [
        anchor for anchor in anchors if anchor.get_attribute("href") == target_href
    ]
    if len(matches) != 1:
        raise ValueError(f"Expected exactly 1 matching <a>, found {len(matches)}")

    anchor = matches[0]
    return anchor.text.strip()


def _open_event(event: Event, login_info: LoginInfo) -> webdriver.Chrome:
    driver = webdriver.Chrome()
    driver.get("https://www.usabracketing.com/login")

    _login_website(driver, login_info)

    quoted_event_id = urllib.parse.quote(event.event_id)
    url = f"https://www.usabracketing.com/events/{quoted_event_id}"
    driver.get(url)
    time.sleep(0.5)

    event_name = _get_event_name(driver, event.event_id)
    if event_name != event.name:
        raise RuntimeError(
            "Tournament name does not agree with name on USA Bracketing",
            event.name,
            event_name,
        )

    return driver


def _navigate_to_wrestlers(driver: webdriver.Chrome) -> None:
    url = driver.current_url
    wrestlers_url = f"{url}/wrestlers"
    driver.get(wrestlers_url)


def _show_100_per_page(driver: webdriver.Chrome) -> None:
    select_elem = WebDriverWait(driver, _WAIT_TIME).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'select[wire\\:model\\.live="perPage"]')
        )
    )
    select = Select(select_elem)
    select.select_by_value("100")
    time.sleep(2.0)


def _capture_wrestlers_table(driver: webdriver.Chrome) -> str:
    tables = driver.find_elements(By.TAG_NAME, "table")
    if len(tables) != 1:
        raise RuntimeError("Unexpected page layout, table count", len(tables))

    table = tables[0]
    html = table.get_attribute("outerHTML")
    time.sleep(2.0)
    return html


def _make_weights_next_page_ready(
    range_start: int,
) -> Callable[[webdriver.Chrome], str | None]:
    """Find the "Showing 26 to 50" text and wait for our page to load.

    <p class="text-sm text-gray-700 leading-5 mr-2">
      <span>Showing</span>
      <span class="font-medium">1</span>
      <span>to</span>
      <span class="font-medium">25</span>
    </p>
    """
    start_str = f"{range_start}"
    xpath_query = "//span[normalize-space(.)='Showing']/following-sibling::span[1]"

    def _weights_next_page_ready(driver: webdriver.Chrome) -> str | None:
        span = driver.find_element(By.XPATH, xpath_query)
        if span is None:
            return None

        text = span.text.strip()
        return text if text == start_str else None

    return _weights_next_page_ready


def _weights_click_next_page(driver: webdriver.Chrome, page_number: int) -> bool:
    range_start = 100 * page_number + 1

    buttons = driver.find_elements(By.CSS_SELECTOR, 'button[rel="next"]')

    if len(buttons) not in (0, 2):
        raise RuntimeError("Unexpected number of next buttons", len(buttons))

    next_page_exists = len(buttons) == 2
    if next_page_exists:
        button = buttons[0]
        button.click()
        predicate = _make_weights_next_page_ready(range_start)
        WebDriverWait(driver, _WAIT_TIME).until(predicate)
        time.sleep(0.5)

    return next_page_exists


def _fetch_athlete_weights(event: Event, login_info: LoginInfo) -> dict[str, str]:
    driver = _open_event(event, login_info)
    _navigate_to_wrestlers(driver)
    _show_100_per_page(driver)

    captured_html: dict[str, str] = {}

    next_page_exists = True
    previous_html: str | None = None
    # NOTE: This is a bounded `for` loop instead of a `while` loop.
    for i in range(10000):
        if not next_page_exists:
            break

        time.sleep(5.0)
        html = _capture_wrestlers_table(driver)
        loop_count = 4
        for _ in range(loop_count):
            if html != previous_html:
                break

            time.sleep(5.0)
            html = _capture_wrestlers_table(driver)

        if html == previous_html:
            raise ValueError("HTML did not change after sleeping", loop_count)

        key = f"page-{i}"
        captured_html[key] = html

        # Prepare for next iteration of loop
        next_page_exists = _weights_click_next_page(driver, i)
        previous_html = html

    if next_page_exists:
        raise RuntimeError("Exited loop without terminating")

    driver.quit()

    return captured_html


def save_all_participants(event: Event, login_info: LoginInfo) -> None:
    event_id = event.event_id
    filename = (
        _HERE / "_raw-data" / "usabracketing" / f"{event_id}.participants-html.json"
    )
    filename_relative = filename.relative_to(_HERE)
    if filename.exists():
        print(f"./{filename_relative} already exists")
        return

    print(f"Fetching ./{filename_relative} ...")
    captured_html = _fetch_athlete_weights(event, login_info)
    as_json = json.dumps(captured_html, indent=2, sort_keys=True)

    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
    print(f"Saved ./{filename_relative}")


class _DictStrStr(pydantic.RootModel[dict[str, str]]):
    pass


def _load_all_html_participants(event_id: str) -> dict[str, str]:
    filename = (
        _HERE / "_raw-data" / "usabracketing" / f"{event_id}.participants-html.json"
    )
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _DictStrStr.model_validate_json(as_json)
    return validated.root


def _click_results(driver: webdriver.Chrome) -> None:
    reports_link = WebDriverWait(driver, _WAIT_TIME).until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[.//div[contains(text(),'Reports')]]")
        )
    )

    reports_link.click()


def _choose_ap_bouts(driver: webdriver.Chrome) -> None:
    # Wait until the report <select> is clickable
    report_select_element = WebDriverWait(driver, _WAIT_TIME).until(
        EC.element_to_be_clickable((By.ID, "report"))
    )

    # Wrap it in Selenium's Select
    report_select = Select(report_select_element)

    # Select the option by value
    report_select.select_by_value("ap_bouts")


def _allow_all_predicate(driver: webdriver.Chrome) -> None:
    all_my_wrestlers = driver.find_elements(By.ID, "my_wrestlers")
    all_my_teams = driver.find_elements(By.ID, "my_teams")

    my_wrestlers = None
    if len(all_my_wrestlers) > 1:
        raise RuntimeError("Unexpected `my_wrestlers` count")
    elif len(all_my_wrestlers) == 1:
        my_wrestlers = all_my_wrestlers[0]

    my_teams = None
    if len(all_my_teams) > 1:
        raise RuntimeError("Unexpected `my_teams` count")
    elif len(all_my_teams) == 1:
        my_teams = all_my_teams[0]

    if my_teams is not None and my_wrestlers is not None:
        raise RuntimeError("Unexpected both `my_teams` and `my_wrestlers` present")

    return my_teams or my_wrestlers


def _allow_all(driver: webdriver.Chrome) -> None:
    # Wait until the "My Wrestlers Only" or "My Teams Only" <select> is clickable
    my_only_select_element = WebDriverWait(driver, _WAIT_TIME).until(
        _allow_all_predicate
    )

    my_only_select = Select(my_only_select_element)

    # Select the option by value
    time.sleep(2.0)
    my_only_select.select_by_value("")


class _OptionInfo(_ForbidExtra):
    value: str
    label: str


def _all_round_option_values(driver: webdriver.Chrome) -> list[_OptionInfo]:
    select_element = WebDriverWait(driver, _WAIT_TIME).until(
        EC.presence_of_element_located((By.ID, "round_ids"))
    )

    select = Select(select_element)

    options: list[_OptionInfo] = []
    for opt in select.options:
        options.append(
            _OptionInfo(value=opt.get_attribute("value"), label=opt.text.strip())
        )

    return options


def _has_multiple_tabs(driver: webdriver.Chrome):
    return len(driver.window_handles) > 1


def _capture_round_html(
    driver: webdriver.Chrome, option_info: _OptionInfo, original_window: str
) -> str | None:
    # Clear old rounds and pick round ID
    round_select_outer = WebDriverWait(driver, _WAIT_TIME).until(
        EC.presence_of_element_located((By.ID, "round_ids"))
    )
    round_select = Select(round_select_outer)
    round_select.deselect_all()
    time.sleep(0.05)
    round_select.select_by_value(option_info.value)
    time.sleep(0.05)

    # Click "Submit"
    submit_xpath = "//button[normalize-space()='Submit']"
    submit_button = WebDriverWait(driver, _WAIT_TIME).until(
        EC.element_to_be_clickable((By.XPATH, submit_xpath))
    )
    submit_button.click()

    # Wait until the new tab exists
    WebDriverWait(driver, _WAIT_TIME).until(_has_multiple_tabs)

    # Switch to the new tab
    new_handles = [
        handle for handle in driver.window_handles if handle != original_window
    ]
    (new_window,) = new_handles
    driver.switch_to.window(new_window)

    # Wait until content finishes loading
    WebDriverWait(driver, _LONG_CONTENT_WAIT_TIME).until(
        EC.url_contains("/printing/matches")
    )

    # Grab the full HTML for the bracket once loaded
    root_div_element = WebDriverWait(driver, _WAIT_TIME).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "body > div[style='font-size:12pt;']")
        )
    )
    round_html = root_div_element.get_attribute("outerHTML")

    # Close the current tab
    driver.close()

    # Back to original tab
    driver.switch_to.window(original_window)

    return round_html


def _fetch_tournament_rounds(event: Event, login_info: LoginInfo) -> dict[str, str]:
    driver = _open_event(event, login_info)
    _click_results(driver)
    _choose_ap_bouts(driver)
    _allow_all(driver)
    all_rounds = _all_round_option_values(driver)

    original_window = driver.current_window_handle
    captured_html: dict[str, str] = {}
    for option in all_rounds:
        key = option.label
        if key in captured_html:
            raise KeyError("Duplicate key", key)

        html = _capture_round_html(driver, option, original_window)
        if html is not None:
            captured_html[key] = html

    driver.quit()

    return captured_html


def save_result_html(event: Event, login_info: LoginInfo) -> None:
    event_id = event.event_id
    filename = _HERE / "_raw-data" / "usabracketing" / f"{event_id}.results-html.json"
    filename_relative = filename.relative_to(_HERE)
    if filename.exists():
        print(f"./{filename_relative} already exists")
        return

    print(f"Fetching ./{filename_relative} ...")
    captured_html = _fetch_tournament_rounds(event, login_info)
    as_json = json.dumps(captured_html, indent=2, sort_keys=True)

    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
    print(f"Saved ./{filename_relative}")


def load_result_html(event_id: str) -> dict[str, str]:
    filename = _HERE / "_raw-data" / "usabracketing" / f"{event_id}.results-html.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _DictStrStr.model_validate_json(as_json)
    return validated.root


def _extract_wrestlers_columns1(
    columns: tuple[str, ...],
) -> tuple[str, str, str, str, str]:
    """Extract values for `_WEIGHTS_HEADERS1`"""
    first_name, last_name, team, _, group, weight_str = columns
    return first_name, last_name, team, group, weight_str


def _extract_wrestlers_columns2(
    columns: tuple[str, ...],
) -> tuple[str, str, str, str, str]:
    """Extract values for `_WEIGHTS_HEADERS2`"""
    _, first_name, last_name, team, _, group, weight_str, _, _ = columns
    return first_name, last_name, team, group, weight_str


def _extract_wrestlers_columns3(
    columns: tuple[str, ...],
) -> tuple[str, str, str, str, str]:
    """Extract values for `_WEIGHTS_HEADERS3`"""
    _, first_name, last_name, team, _, group, _, _ = columns
    weight_str = ""
    return first_name, last_name, team, group, weight_str


def _extract_wrestlers_columns4(
    columns: tuple[str, ...],
) -> tuple[str, str, str, str, str]:
    """Extract values for `_WEIGHTS_HEADERS4`"""
    _, first_name, last_name, team, _, group, weight_str = columns
    return first_name, last_name, team, group, weight_str


def _extract_wrestlers_columns5(
    columns: tuple[str, ...],
) -> tuple[str, str, str, str, str]:
    """Extract values for `_WEIGHTS_HEADERS5`"""
    _, first_name, last_name, team, _, group, weight_str, _ = columns
    return first_name, last_name, team, group, weight_str


def _extract_wrestlers_columns6(
    columns: tuple[str, ...],
) -> tuple[str, str, str, str, str]:
    """Extract values for `_WEIGHTS_HEADERS6`"""
    _, first_name, last_name, team, _, group, weight_str, _ = columns
    return first_name, last_name, team, group, weight_str


def _extract_wrestlers_columns7(
    columns: tuple[str, ...],
) -> tuple[str, str, str, str, str]:
    """Extract values for `_WEIGHTS_HEADERS7`"""
    _, first_name, last_name, team, group, _, _ = columns
    weight_str = ""
    return first_name, last_name, team, group, weight_str


def _extract_wrestlers_columns8(
    columns: tuple[str, ...],
) -> tuple[str, str, str, str, str]:
    """Extract values for `_WEIGHTS_HEADERS8`"""
    _, first_name, last_name, team, group, _ = columns
    weight_str = ""
    return first_name, last_name, team, group, weight_str


def _parse_weight_value(weight_str: str, info: str) -> decimal.Decimal | None:
    if weight_str == "":
        return None
    if weight_str == "Log":
        return None

    try:
        as_decimal = decimal.Decimal(weight_str)
    except ValueError as exc:
        raise ValueError("Invalid weight", weight_str, info) from exc

    if str(as_decimal) != weight_str:
        raise NotImplementedError(
            "Unexpected decimal conversion", as_decimal, weight_str
        )

    return as_decimal


def _parse_team_full(team_full: str) -> tuple[str, str | None]:
    parts = team_full.rsplit(", ", 1)
    if len(parts) == 1:
        return team_full, None

    team, extra = parts
    team_state = _ALLOWED_TEAM_EXTRA.get(extra)
    if team_state is None:
        raise RuntimeError("Unexpected team line extra", extra, team_full)

    return team.strip(), team_state


def _parse_athlete_weights(
    html: str, info: str
) -> dict[bracket_util.AthleteWeightKey, bracket_util.AthleteWeight]:
    """Parse weights from "Wrestlers" page from an event on USA Bracketing."""
    all_weights: dict[bracket_util.AthleteWeightKey, bracket_util.AthleteWeight] = {}
    soup = bs4.BeautifulSoup(html, features="html.parser")

    (table,) = soup.find_all("table")
    rows = table.find_all("tr")

    all_th = rows[0].find_all("th")
    headers = tuple(
        th.find("span", class_="flex items-center").text.strip() for th in all_th
    )

    if headers == _WEIGHTS_HEADERS1:
        extract_func = _extract_wrestlers_columns1
    elif headers == _WEIGHTS_HEADERS2:
        extract_func = _extract_wrestlers_columns2
    elif headers == _WEIGHTS_HEADERS3:
        extract_func = _extract_wrestlers_columns3
    elif headers == _WEIGHTS_HEADERS4:
        extract_func = _extract_wrestlers_columns4
    elif headers == _WEIGHTS_HEADERS5:
        extract_func = _extract_wrestlers_columns5
    elif headers == _WEIGHTS_HEADERS6:
        extract_func = _extract_wrestlers_columns6
    elif headers == _WEIGHTS_HEADERS7:
        extract_func = _extract_wrestlers_columns7
    elif headers == _WEIGHTS_HEADERS8:
        extract_func = _extract_wrestlers_columns8
    else:
        raise RuntimeError("Unexpected headers for table", info, headers)

    for row in rows[1:]:
        columns = tuple(
            td.text.strip().strip("\xa0").strip() for td in row.find_all("td")
        )
        first_name, last_name, team_full, group, weight_str = extract_func(columns)
        name = f"{first_name} {last_name}"
        weight = _parse_weight_value(weight_str, info)
        team, team_state = _parse_team_full(team_full)

        athlete_weight = bracket_util.AthleteWeight(
            name=name, group=group, team=team, team_state=team_state, weight=weight
        )
        key = athlete_weight.to_key()
        if key in all_weights:
            if all_weights[key] != athlete_weight:
                raise ValueError(
                    "Unexpected non-matching rows",
                    key,
                    athlete_weight,
                    all_weights[key],
                )
        else:
            all_weights[key] = athlete_weight

    return all_weights


def _athlete_weight_sort(
    athlete_weight: bracket_util.AthleteWeight,
) -> bracket_util.AthleteWeightKey:
    return athlete_weight.to_key()


class _AthleteWeights(pydantic.RootModel[list[bracket_util.AthleteWeight]]):
    pass


def transform_all_participants(event: Event) -> None:
    event_id = event.event_id
    filename = _HERE / "_raw-data" / "usabracketing" / f"{event_id}.participants.json"
    filename_relative = filename.relative_to(_HERE)
    if filename.exists():
        print(f"./{filename_relative} already exists")
        return

    print(f"Transforming ./{filename_relative} ...")
    captured_html = _load_all_html_participants(event_id)

    all_weights: dict[bracket_util.AthleteWeightKey, bracket_util.AthleteWeight] = {}
    for key, html in captured_html.items():
        info = f"{event_id}::{key}"
        page_weights = _parse_athlete_weights(html, info)
        for weight_key, weight_value in page_weights.items():
            if weight_key in all_weights:
                raise KeyError("Athlete already parsed", weight_key)
            all_weights[weight_key] = weight_value

    weights_list = sorted(all_weights.values(), key=_athlete_weight_sort)
    to_serialize = _AthleteWeights(root=weights_list)
    as_json = to_serialize.model_dump_json(indent=2)
    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
    print(f"Saved ./{filename_relative}")


def load_all_participants(event_id: str) -> list[bracket_util.AthleteWeight]:
    filename = _HERE / "_raw-data" / "usabracketing" / f"{event_id}.participants.json"
    with open(filename, "rb") as file_obj:
        as_json = file_obj.read()

    validated = _AthleteWeights.model_validate_json(as_json)
    return validated.root


class _ElementType(enum.Enum):
    START = "start"
    DIVISION = "division"
    ROUND = "round"
    BRACKET = "bracket"
    MATCH = "match"


class _MatchEntry(_ForbidExtra):
    division: str
    round_: str
    bracket: str
    match_line: str


def _parse_tournament_round(html: str, match_lines: list[_MatchEntry]) -> None:
    """Parse a round from a tournament on USA Bracketing.

    These will be of the form:

        <div style="font-size: 12pt">
          <p style="margin-top: 10px; font-weight: bold">Tots</p>
          <p style="margin-top: 5px; font-weight: bold">Round 1</p>
          <p style="margin-top: 10px; font-weight: bold">Bantam</p>
          <p style="margin-top: 5px; font-weight: bold">Round 1</p>
          <p style="margin-top: 5px; font-weight: bold">52B</p>
          <p>{MATCH1 ...}</p>
          <p>{MATCH2 ...}</p>
          ...
        </div>

    I.e. the element is **ALWAYS** a <p> and the previous element + inline CSS
    `style` is the only thing we can use to determine what type of element it
    is.
    """
    soup = bs4.BeautifulSoup(html, features="html.parser")
    all_p = soup.find_all("p")

    division: str | None = None
    round_: str | None = None
    bracket: str | None = None
    previous_type = _ElementType.START
    # NOTE: This implements a small state machine between
    for entry_p in all_p:
        style = entry_p.get("style")
        entry_text = entry_p.text.strip()

        if style == _P_STYLE_DIVISION:
            if previous_type not in (
                _ElementType.START,
                _ElementType.MATCH,
                _ElementType.ROUND,
            ):
                raise RuntimeError("Unexpected style for division", entry_p)
            division = entry_text
            previous_type = _ElementType.DIVISION
            continue

        if style == _P_STYLE_ROUND_OR_BRACKET:
            if previous_type == _ElementType.DIVISION:
                round_ = entry_text
                previous_type = _ElementType.ROUND
                continue

            if previous_type in (_ElementType.ROUND, _ElementType.MATCH):
                bracket = entry_text
                previous_type = _ElementType.BRACKET
                continue

            raise RuntimeError("Unexpected style for entry", entry_p, previous_type)

        if style is not None:
            raise NotImplementedError("Unexpected style in state machine", style)

        if previous_type not in (_ElementType.MATCH, _ElementType.BRACKET):
            raise RuntimeError("Unexpected element", entry_p, previous_type)

        if division is None or round_ is None or bracket is None:
            raise RuntimeError(
                "Unexpected match location in state machine",
                entry_p,
                previous_type,
                division,
                round_,
                bracket,
            )

        match_lines.append(
            _MatchEntry(
                division=division,
                round_=round_,
                bracket=bracket,
                match_line=entry_text,
            )
        )

        previous_type = _ElementType.MATCH


def _split_match_line(match_line: str) -> tuple[str, str, str]:
    split_parts: tuple[str, str, str] | None = None
    for result_type in _ALL_RESULT_TYPES:
        split_text = f" {result_type} "
        parts = match_line.split(split_text)
        if len(parts) == 2:
            if split_parts is not None:
                raise ValueError(
                    "Duplicate matches for line", split_text, split_parts, match_line
                )

            before, after = parts
            split_parts = result_type, before, after
        elif len(parts) != 1:
            raise NotImplementedError(
                "Unexpected match for split text", split_text, match_line
            )

    if split_parts is None:
        raise ValueError("Failed to split line", match_line)

    return split_parts


def _result_to_win_type(result_type: str) -> bracket_util.WinType:
    if result_type == "Dec.":
        return bracket_util.WinType.DECISION

    if result_type == "SV":
        return bracket_util.WinType.DECISION

    if result_type == "TB":
        return bracket_util.WinType.DECISION

    if result_type == "Ult. Tie Br.":
        return bracket_util.WinType.DECISION

    if result_type == "Maj.":
        return bracket_util.WinType.MAJOR_DECISION

    if result_type == "T.F.":
        return bracket_util.WinType.TECH_FALL

    if result_type == "F.":
        return bracket_util.WinType.FALL

    if result_type == "F.-SV":
        return bracket_util.WinType.FALL

    raise NotImplementedError("Unsupported value", result_type)


def _normalize_athlete_text(
    athlete_text: str,
    *,
    invalid_athlete_text: dict[str, str],
) -> str:
    known_key = invalid_athlete_text.get(athlete_text)
    if known_key is not None:
        return known_key

    name, team_with_extra = athlete_text.split("(", 1)

    if ")" in team_with_extra:
        team, _ = team_with_extra.split(")", 1)
    else:
        team = team_with_extra

    name_parts = name.split()
    name = " ".join(name_parts)
    team = team.strip()

    return f"{name}::{team}"


def _normalize_division_part(part: str) -> str:
    if part == "tots":
        return "tot"

    if part == "6u":
        return "tot"

    if part == "&":
        return ""

    if part in ("8u", "ban"):
        return "bantam"

    if part in ("10u", "int"):
        return "intermediate"

    if part in ("12u", "nov"):
        return "novice"

    if part in ("14u", "sen"):
        return "senior"

    if part == "open":
        return ""

    if part == "b":
        return "boys"

    if part == "g":
        return "girls"

    return part


def _normalize_division(division_str: str) -> bracket_util.Division:
    normalized = division_str.lower()

    normalized = normalized.replace("1/1/2020 & after", "tot")
    normalized = normalized.replace("6 & younger", "tot")
    normalized = normalized.replace("1/1/2018 - 12/31/2019", "bantam")
    normalized = normalized.replace("6, 7, & 8", "bantam")
    normalized = normalized.replace("1/1/2016 - 12/31/2017", "intermediate")
    normalized = normalized.replace("8, 9, & 10", "intermediate")
    normalized = normalized.replace("1/1/2014 - 12/31/2015", "novice")
    normalized = normalized.replace("10, 11, & 12", "novice")
    normalized = normalized.replace("9/1/2011 - 12/31/2013", "senior")
    normalized = normalized.replace("12, 13, & 14", "senior")

    normalized = normalized.replace("-", " ")
    normalized = normalized.replace("(", " ")
    normalized = normalized.replace(")", " ")
    normalized = normalized.replace("/", " ")

    parts: list[str] = []
    for part in normalized.split():
        normalized_part = _normalize_division_part(part)
        if normalized_part == "":
            continue
        if normalized_part in parts:
            continue
        parts.append(normalized_part)

    parts.sort()
    normalized = " ".join(parts)

    if normalized in ("tot", "boys tot", "boys girls tot"):
        return bracket_util.Division.TOT

    if normalized in ("bantam", "bantam boys"):
        return bracket_util.Division.BANTAM

    if normalized in ("intermediate", "boys intermediate"):
        return bracket_util.Division.INTERMEDIATE

    if normalized in ("novice", "boys novice"):
        return bracket_util.Division.NOVICE

    if normalized in ("senior", "boys senior"):
        return bracket_util.Division.SENIOR

    if normalized == "girls tot":
        return bracket_util.Division.GIRLS_TOT

    if normalized == "bantam girls":
        return bracket_util.Division.GIRLS_BANTAM

    if normalized == "girls intermediate":
        return bracket_util.Division.GIRLS_INTERMEDIATE

    if normalized == "girls novice":
        return bracket_util.Division.GIRLS_NOVICE

    if normalized == "girls senior":
        return bracket_util.Division.GIRLS_SENIOR

    raise NotImplementedError("Unknown division", normalized, division_str)


def _to_result(
    match_entry: _MatchEntry,
    participant_keys: frozenset[str],
    *,
    invalid_athlete_text: dict[str, str],
    custom_division_mapping: dict[tuple[str, str | None], bracket_util.Division],
) -> bracket_util.Result | None:
    split_parts = _split_match_line(match_entry.match_line)
    result_type, before, after = split_parts
    if result_type in _NO_RESULT_RESULT_TYPES:
        return None

    winner_text = before
    loser_text, result = after.rsplit(",", 1)

    win_type = _result_to_win_type(result_type)

    winning_participant = _normalize_athlete_text(
        winner_text, invalid_athlete_text=invalid_athlete_text
    )
    losing_participant = _normalize_athlete_text(
        loser_text, invalid_athlete_text=invalid_athlete_text
    )

    if winning_participant not in participant_keys:
        winning_participant = f"{winning_participant} - Male"
    if winning_participant not in participant_keys:
        raise ValueError("Unknown participant", winner_text, winning_participant)

    if losing_participant not in participant_keys:
        losing_participant = f"{losing_participant} - Male"
    if losing_participant not in participant_keys:
        raise ValueError("Unknown participant", loser_text, losing_participant)

    division = custom_division_mapping.get((match_entry.division, None))
    if division is None:
        division = custom_division_mapping.get(
            (match_entry.division, match_entry.bracket)
        )
    if division is None:
        division = _normalize_division(match_entry.division)

    return bracket_util.Result(
        weight=match_entry.bracket,
        round=match_entry.round_,
        division_str=match_entry.division,
        division=division,
        winning_participant=winning_participant,
        losing_participant=losing_participant,
        result=result.strip(),
        win_type=win_type,
    )


def parse_tournament_rounds(
    html_results: dict[str, str],
    participants: list[bracket_util.AthleteWeight],
    *,
    invalid_athlete_text: dict[str, str],
    custom_division_mapping: dict[tuple[str, str | None], bracket_util.Division],
) -> list[bracket_util.Result]:
    participant_keys: set[str] = set()
    for athlete_weight in participants:
        full_name = athlete_weight.name
        team_name = athlete_weight.team
        participant_key = bracket_util.get_participant_key(
            full_name=full_name, team_name=team_name
        )
        participant_keys.add(participant_key)

    match_lines: list[_MatchEntry] = []
    for page_html in html_results.values():
        _parse_tournament_round(page_html, match_lines)

    mapped_results: list[bracket_util.Result] = []
    frozen_participant_keys = frozenset(participant_keys)
    for match_entry in match_lines:
        mapped_result = _to_result(
            match_entry,
            frozen_participant_keys,
            invalid_athlete_text=invalid_athlete_text,
            custom_division_mapping=custom_division_mapping,
        )
        if mapped_result is None:
            continue

        mapped_results.append(mapped_result)

    return mapped_results
