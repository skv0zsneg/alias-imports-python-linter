import ast
import some.thing
from one import two, three

from foo.buzz import bar as buzz_bar  # OK
from foo.buzz import (
    bar as buzz_bar,  # OK
    fuzz as buzz_fuzz,  # OK
    fuzz as __fuzz__  # BAD
)

from foo.buzz import bar as special_bar  # BAD
