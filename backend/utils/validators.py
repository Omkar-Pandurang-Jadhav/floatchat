from datetime import datetime
from backend.utils.error_handlers import AppError


ALLOWED_OCEANS = {"indian", "pacific", "atlantic", "southern"}
ALLOWED_VARIABLES = {"temperature", "salinity", "pressure"}


def validate_ocean(ocean: str):
    ocean = ocean.lower()
    if ocean not in ALLOWED_OCEANS:
        raise AppError(f"Invalid ocean: {ocean}")
    return ocean


def validate_variable(variable: str):
    variable = variable.lower()
    if variable not in ALLOWED_VARIABLES:
        raise AppError(f"Invalid variable: {variable}")
    return variable


def parse_date(date_str: str | None):
    if date_str is None:
        return None
    try:
        return datetime.fromisoformat(date_str)
    except ValueError:
        raise AppError("Date must be in YYYY-MM-DD format")


def validate_depth(min_depth, max_depth):
    if min_depth is not None and max_depth is not None:
        if min_depth > max_depth:
            raise AppError("min_depth cannot be greater than max_depth")
