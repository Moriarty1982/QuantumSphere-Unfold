"""Pure blindness test shared by the counterterm registry and the prediction register.

A comparison datum ``{source, label, version}`` is not blind with respect to a
fit when the same ``(source, label)`` occurs in that fit's ``fitted_on`` data.
``same_version`` tells whether exactly that release was used.  The function
needs no database, so recipes can use it without the statement store.
"""


def blindness_findings(fits, data):
    """Return one finding per (fit, datum) pair that shares source and label.

    ``fits`` is an iterable of dicts with ``scheme``, ``status`` and
    ``fitted_on`` (``None`` or a dict with ``data`` and optional ``scan``).
    """
    findings = []
    for fit in fits:
        fitted_on = fit['fitted_on']
        if fitted_on is None:
            continue
        fitted = {(item['source'], item['label']): item for item in fitted_on['data']}
        for item in data:
            hit = fitted.get((item['source'], item['label']))
            if hit is not None:
                findings.append({'scheme': fit['scheme'], 'status': fit['status'], 'datum': item,
                                 'fitted_version': hit['version'],
                                 'same_version': hit['version'] == item['version'],
                                 'scan': fitted_on.get('scan')})
    return findings
