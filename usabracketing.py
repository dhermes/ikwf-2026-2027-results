import datetime
import json
import os
import pathlib
import time
import urllib.parse
from collections.abc import Callable

import pydantic
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC  # noqa: N812
from selenium.webdriver.support.ui import Select, WebDriverWait

_HERE = pathlib.Path(__file__).resolve().parent
_WAIT_TIME = 3
_ENV_USERNAME = "USA_BRACKETING_USERNAME"
_ENV_PASSWORD = "USA_BRACKETING_PASSWORD"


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


def fetch_athlete_weights(event: Event, login_info: LoginInfo) -> dict[str, str]:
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
    filename = _HERE / "_raw-data" / "usabracketing" / f"{event_id}.participants.json"
    filename_relative = filename.relative_to(_HERE)
    if filename.exists():
        print(f"./{filename_relative} already exists")
        return

    print(f"Fetching ./{filename_relative} ...")
    captured_html = fetch_athlete_weights(event, login_info)
    as_json = json.dumps(captured_html, indent=2, sort_keys=True)

    with open(filename, "w") as file_obj:
        file_obj.write(as_json)
    print(f"Saved ./{filename_relative}")
