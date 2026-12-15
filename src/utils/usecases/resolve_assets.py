import json
from typing import TypedDict
from urllib.request import urlopen

from utils.logger import create_logger, logging_function
from utils.models import AssetInfo, AssetPackage, DecodedJwtInfo

logger = create_logger(__name__)

TARGETS_MACOS = ["aarch64-apple-darwin"]
TARGETS_LINUX_ARM64 = ["aarch64-unknown-linux-musl", "aarch64-unknown-linux-gnu"]
TARGETS_LINUX_AMD64 = ["x86_64-unknown-linux-musl", "x86_64-unknown-linux-gnu"]


class _ReleaseAsset(TypedDict):
    name: str
    browser_download_url: str
    digest: str


@logging_function(logger)
def resolve_assets(*, jwt_info: DecodedJwtInfo) -> AssetInfo:
    url = f"https://api.github.com/repos/{jwt_info.repository}/releases/tags/{jwt_info.version}"

    with urlopen(url) as response:
        all_assets = json.load(response)["assets"]

    return AssetInfo(
        asset_macos=parse_asset(all_assets=all_assets, all_targets=TARGETS_MACOS),
        asset_linux_arm64=parse_asset(
            all_assets=all_assets, all_targets=TARGETS_LINUX_ARM64
        ),
        asset_linux_amd64=parse_asset(
            all_assets=all_assets, all_targets=TARGETS_LINUX_AMD64
        ),
    )


@logging_function(logger)
def parse_asset(
    *, all_assets: list[_ReleaseAsset], all_targets: list[str]
) -> AssetPackage | None:
    for asset in all_assets:
        name = asset["name"]
        if any(target in name for target in all_targets):
            return AssetPackage(
                url=asset["browser_download_url"],
                sha256=asset["digest"].split(":")[1],
            )

    return None
