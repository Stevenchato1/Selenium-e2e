"""Behave hooks for the Selenium project: start a Chrome driver per scenario and capture screenshots on failure."""
import re
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR))

from config import BASE_URL, HEADLESS, SCREENSHOT_DIR, TIMEOUT_SECONDS  # noqa: E402
from pages.selenium_pages.app import SeleniumApp  # noqa: E402

TOOL = "selenium"


def _slug(text: str) -> str:
    """Make a filesystem-safe name from a scenario or step title."""
    return re.sub(r"[^a-zA-Z0-9]+", "_", text).strip("_")[:120]


def before_scenario(context, scenario):
    context.tool = TOOL
    context.app = SeleniumApp(base_url=BASE_URL, headless=HEADLESS, timeout=TIMEOUT_SECONDS)
    context.app.start()


def after_step(context, step):
    """Evidence: save a screenshot whenever a step fails."""
    if "failed" not in str(step.status).lower():
        return
    app = getattr(context, "app", None)
    if app is None:
        return
    path = SCREENSHOT_DIR / TOOL / f"{_slug(context.scenario.name)}__{_slug(step.name)}.png"
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        app.screenshot(path)
        print(f"Screenshot saved: {path}")
    except Exception as exc:  # evidence must never hide the real failure
        print(f"Could not capture screenshot: {exc}")


def after_scenario(context, scenario):
    """Always quit the driver, even when the scenario failed."""
    app = getattr(context, "app", None)
    if app is not None:
        try:
            app.stop()
        finally:
            context.app = None
