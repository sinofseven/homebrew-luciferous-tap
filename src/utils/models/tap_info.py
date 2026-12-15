import json
from pathlib import Path

from pydantic import BaseModel, Field

FILENAME_TAP_INFO = "tap_info.json"


class TapPackage(BaseModel):
    name: str
    description: str
    display_name: str | None = None
    url: str


class TapInfo(BaseModel):
    mapping_casks: dict[str, TapPackage] = Field(default_factory=dict)
    mapping_formulas: dict[str, TapPackage] = Field(default_factory=dict)

    @staticmethod
    def load() -> TapInfo:
        return TapInfo.model_validate_json(
            Path(FILENAME_TAP_INFO).read_text(encoding="utf-8")
        )

    def save(self) -> None:
        data = json.dumps(self.model_dump(), indent=2, ensure_ascii=False)
        Path(FILENAME_TAP_INFO).write_text(data, encoding="utf-8")

    def update_formula(
        self, *, name: str, description: str, display_name: str | None, url: str
    ) -> None:
        self.mapping_formulas[name] = TapPackage(
            name=name, description=description, display_name=display_name, url=url
        )
