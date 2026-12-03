"""Pure aggregate view controls; no database access or input mutation."""

from scripts.public_data import require_candidate

ALL_SOURCES = 'all'
ALL_METRICS = 'all'
SOURCE_LABELS = (
    ('stg_shop', 'Shop records'),
    ('stg_target', 'Target records'),
    ('stg_product', 'Catalogue records'),
)
SOURCE_OPTIONS = (ALL_SOURCES,) + tuple(key for key, _ in SOURCE_LABELS)
SEARCH_FIELDS = ('metric_id', 'display_label', 'calculation', 'source',
                 'scope', 'limitation', 'unit')


def _candidate_only(data):
    require_candidate(data)


def normalize_source(selection):
    """Reset unknown or stale selections to the all-source view."""
    return selection if selection in SOURCE_OPTIONS else ALL_SOURCES


def source_rows(data, selection=ALL_SOURCES):
    """Return fresh display rows from validated inventory, in chart order."""
    _candidate_only(data)
    selection = normalize_source(selection)
    inventory = data['inventory']
    return tuple(
        {'table': key, 'label': label, 'rows': inventory[key]['rows'],
         'blank_cells': inventory[key]['blank_cells']}
        for key, label in SOURCE_LABELS
        if selection == ALL_SOURCES or key == selection
    )


def source_totals(data, selection=ALL_SOURCES):
    rows = source_rows(data, selection)
    return {'rows': sum(item['rows'] for item in rows),
            'blank_cells': sum(item['blank_cells'] for item in rows)}


def search_metric_ids(data, query=''):
    """Case-insensitive literal search, retaining validated metric order."""
    _candidate_only(data)
    needle = query.strip().casefold()
    return tuple(key for key, item in data['metrics'].items()
                 if not needle or any(needle in item[field].casefold()
                                      for field in SEARCH_FIELDS))


def normalize_metric(selection, matched_ids):
    """Reset an invalid or filtered-out metric selection to all matches."""
    return selection if selection in matched_ids else ALL_METRICS


def visible_metric_ids(matched_ids, selection=ALL_METRICS):
    """No matches means no definitions; never substitute unrelated results."""
    selection = normalize_metric(selection, matched_ids)
    return tuple(matched_ids) if selection == ALL_METRICS else (selection,)
