from utils.models import FormulaInfoV2

from ._environment import environment


def render_formula(*, formula_info: FormulaInfoV2) -> str:
    return environment.get_template("formula.rb.j2").render(formula=formula_info)
