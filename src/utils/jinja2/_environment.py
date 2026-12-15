from pathlib import Path

from jinja2 import Environment, FileSystemLoader

environment = Environment(
    loader=FileSystemLoader(Path(__file__).resolve().parent / "templates"),
    trim_blocks=True,
    lstrip_blocks=True,
)
