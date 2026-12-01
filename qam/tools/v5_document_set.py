"""Which documents one v5 release package contains.

Author decision of 28 November 2026: v5.0.0 to v5.6.0 shipped two English documents, the full
Companion and the physics edition "Graded carriers and physical readouts" (qam/editions/
v5_physics_article.tex with v5_expanded_*.tex). From v5.7.0 on the package contains the full
Companion only; the English physics paper is the separate record "One Object, Three Frames"
(paper/physics-standalone/).

The switch follows the release version in qam/editions/v5_release.json, so a checkout of any
earlier release commit rebuilds exactly the document set that was published then. The physics
sources stay in the repository for that reason. A build may override the rule explicitly (for
example to inspect the historical edition on current sources); the Zenodo packager does not
accept such an override and always checks the set against the version rule.
"""

# Last release whose package contains the physics edition.
PHYSICS_EDITION_LAST_VERSION = '5.6.0'
CHOICES = ('auto', 'include', 'omit')


def version_tuple(version):
    parts = str(version).strip().removeprefix('v').split('.')
    if len(parts) != 3 or not all(p.isdigit() for p in parts):
        raise ValueError('Expected a version X.Y.Z, got ' + repr(version))
    return tuple(int(p) for p in parts)


def physics_edition_included(version, choice='auto'):
    """True if the package for this release version contains the physics edition."""
    if isinstance(choice, bool):
        choice = 'include' if choice else 'omit'
    if choice not in CHOICES:
        raise ValueError('Unknown physics edition choice: ' + repr(choice))
    if choice != 'auto':
        return choice == 'include'
    return version_tuple(version) <= version_tuple(PHYSICS_EDITION_LAST_VERSION)


def expected_documents(version, choice='auto'):
    """Document keys of one package, full Companion first."""
    return ('full', 'physics') if physics_edition_included(version, choice) else ('full',)
