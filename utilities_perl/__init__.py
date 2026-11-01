"""utilities-perl-py — Python port of the Perl ``utilities-perl`` repo.

A small collection of home-made utility libraries and CLI scripts, ported from
Perl to Python. See ``README.md`` for the full Perl -> Python module mapping.
"""

from .alert import Alert
from .config import GetCommonConfig
from .email_to_hash import EmailToHash
from .prettyprint import (
    data_to_json_pretty,
    print_arrays,
    print_hashes,
    set_array_item,
)
from rpg_common.yaml_walk import get_tablename_keys_data as yaml_walk

__version__ = "0.1.0"

__all__ = [
    "Alert",
    "EmailToHash",
    "GetCommonConfig",
    "__version__",
    "data_to_json_pretty",
    "print_arrays",
    "print_hashes",
    "set_array_item",
    "yaml_walk",
]
