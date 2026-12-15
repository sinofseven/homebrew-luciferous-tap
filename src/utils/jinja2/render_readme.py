from utils.logger import create_logger, logging_function
from utils.models import TapInfo

from ._environment import environment

logger = create_logger(__name__)


@logging_function(logger)
def render_readme(*, tap_name: str, tap_info: TapInfo) -> str:
    return environment.get_template("README.md.j2").render(
        tap_name=tap_name,
        all_casks=tap_info.mapping_casks.values(),
        all_formulas=tap_info.mapping_formulas.values(),
    )
