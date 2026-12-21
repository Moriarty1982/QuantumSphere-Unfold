"""MML 2, stage 1: parser, type checker and static compiler to JSON-MML.

Concept: ``notes/qam_sprache/Entwurf_MML2_Programmiersprache.md``.  The checker
reads the sealed kernel, the registers and the typed frame maps read-only; it
executes nothing and writes no store.
"""

from .check import check_file, check_source  # noqa: F401
from .syntax import MMLSyntaxError, parse  # noqa: F401
