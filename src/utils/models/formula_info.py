from dataclasses import dataclass

from .asset_info import AssetInfo


@dataclass(frozen=True)
class FormulaInfoV2:
    name: str
    file_name: str
    class_name: str
    description: str
    homepage: str
    version: str
    license: str
    assets: AssetInfo
    bin_name: str
    command_test: str
