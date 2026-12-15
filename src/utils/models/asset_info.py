from dataclasses import dataclass


@dataclass(frozen=True)
class AssetPackage:
    url: str
    sha256: str


@dataclass(frozen=True)
class AssetInfo:
    asset_macos: AssetPackage | None = None
    asset_linux_arm64: AssetPackage | None = None
    asset_linux_amd64: AssetPackage | None = None
