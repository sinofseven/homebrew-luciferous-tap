from pathlib import Path

from utils.jinja2 import render_readme
from utils.models import TapInfo

TAP_NAME = "sinofseven/luciferous-tap"


def main() -> None:
    readme = render_readme(tap_name=TAP_NAME, tap_info=TapInfo.load())
    Path("README.md").write_text(readme, encoding="utf-8")
