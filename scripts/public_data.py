"""Strict validator for the separately approved aggregate candidate. No private dependencies."""
import hashlib
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT_SHA256 = '3a27c78aaedb8e9eb9cc8e70834eb52e2b3da9cfe3df19b6cb5825d7c2aedb1b'
APPROVAL_SHA256 = 'aa5c2f512c81a14988abce7471f396945f618d1706a30a8cbc3169abcbcc3f72'
SPECS = {'source_record_count': ('Logical source records (across tables)',
                         'records',
                         'all staging tables',
                         'Sum of source rows',
                         'Logical source records from different tables; not a count of distinct entities.'),
 'source_column_count': ('Original source columns',
                         'columns',
                         'all staging tables',
                         'Sum of original field counts',
                         'Excludes technical ordinals.'),
 'source_blank_cell_count': ('Blank source cells',
                             'cells',
                             'all staging tables',
                             'Count empty or whitespace-only strings',
                             'Blank is not zero or inferred missing-value sentinel.'),
 'recorded_shop_codes': ('Distinct recorded shop codes',
                         'identifiers',
                         'stg_shop',
                         'Count distinct exact nonblank shop codes',
                         'Exact identifier strings in this file snapshot; not confirmed unique real-world '
                         'entities.'),
 'catalogue_sku_count': ('Distinct catalogue SKU identifiers',
                         'identifiers',
                         'stg_product',
                         'Count distinct exact nonblank SKU strings',
                         'Exact identifier strings in this file snapshot; not confirmed unique real-world '
                         'entities.'),
 'catalogue_product_count': ('Distinct catalogue product identifiers',
                             'identifiers',
                             'stg_product',
                             'Count distinct exact nonblank product strings',
                             'Exact identifier strings in this file snapshot; not confirmed unique '
                             'real-world entities.'),
 'catalogue_brand_count': ('Distinct catalogue brand labels',
                           'labels',
                           'stg_product',
                           'Count distinct exact nonblank brand strings',
                           'Source labels; no catalogue-to-target mapping.'),
 'catalogue_type_count': ('Distinct catalogue type labels',
                          'labels',
                          'stg_product',
                          'Count distinct exact nonblank type strings',
                          'Source labels; classification unverified.'),
 'shop_match_rate': ('Recorded shop codes matched',
                     'percent',
                     'stg_shop + stg_target',
                     'Exact nonblank one-to-one matches / distinct nonblank shop codes',
                     'Exact identifier strings in this file snapshot; not confirmed unique real-world '
                     'entities.'),
 'target_match_rate': ('Target records linked by exact nonblank key',
                       'percent',
                       'stg_shop + stg_target',
                       'Matched target rows / all target records',
                       'Exact identifier strings in this file snapshot; not confirmed unique real-world '
                       'entities.'),
 'target_data_complete_rate': ('Recorded shop codes with all 18 matched target fields finite',
                               'percent',
                               'stg_shop + stg_target',
                               'Matched rows with all 18 fields finite / distinct nonblank shop codes',
                               'Finite numeric presence only; not assigned demand, sales, target achievement '
                               'or verified units.'),
 'matched_target_all_blank_count': ('Matched target records with all 18 fields blank',
                                    'records',
                                    'stg_shop + stg_target',
                                    'Count matched rows with all target fields blank',
                                    'Finite numeric presence only; not assigned demand, sales, target '
                                    'achievement or verified units.'),
 'coordinate_pair_complete_rate': ('Finite, globally in-range coordinate pairs',
                                   'percent',
                                   'stg_shop',
                                   'Finite latitude and longitude within global ranges / all shop records',
                                   'Global coordinate range only; CRS, country membership and positional '
                                   'accuracy unverified.'),
 'target_field_complete_prod_1': ('Finite matched field: prod_1',
                                  'percent',
                                  'stg_shop + stg_target',
                                  'Matched rows with finite field / distinct nonblank shop codes',
                                  'Finite numeric presence only; not assigned demand, sales, target '
                                  'achievement or verified units.'),
 'target_field_complete_prod_2': ('Finite matched field: prod_2',
                                  'percent',
                                  'stg_shop + stg_target',
                                  'Matched rows with finite field / distinct nonblank shop codes',
                                  'Finite numeric presence only; not assigned demand, sales, target '
                                  'achievement or verified units.'),
 'target_field_complete_prod_3': ('Finite matched field: prod_3',
                                  'percent',
                                  'stg_shop + stg_target',
                                  'Matched rows with finite field / distinct nonblank shop codes',
                                  'Finite numeric presence only; not assigned demand, sales, target '
                                  'achievement or verified units.'),
 'target_field_complete_prod_4': ('Finite matched field: prod_4',
                                  'percent',
                                  'stg_shop + stg_target',
                                  'Matched rows with finite field / distinct nonblank shop codes',
                                  'Finite numeric presence only; not assigned demand, sales, target '
                                  'achievement or verified units.'),
 'target_field_complete_prod_5': ('Finite matched field: prod_5',
                                  'percent',
                                  'stg_shop + stg_target',
                                  'Matched rows with finite field / distinct nonblank shop codes',
                                  'Finite numeric presence only; not assigned demand, sales, target '
                                  'achievement or verified units.'),
 'target_field_complete_prod_6': ('Finite matched field: prod_6',
                                  'percent',
                                  'stg_shop + stg_target',
                                  'Matched rows with finite field / distinct nonblank shop codes',
                                  'Finite numeric presence only; not assigned demand, sales, target '
                                  'achievement or verified units.'),
 'target_field_complete_prod_7': ('Finite matched field: prod_7',
                                  'percent',
                                  'stg_shop + stg_target',
                                  'Matched rows with finite field / distinct nonblank shop codes',
                                  'Finite numeric presence only; not assigned demand, sales, target '
                                  'achievement or verified units.'),
 'target_field_complete_prod_8': ('Finite matched field: prod_8',
                                  'percent',
                                  'stg_shop + stg_target',
                                  'Matched rows with finite field / distinct nonblank shop codes',
                                  'Finite numeric presence only; not assigned demand, sales, target '
                                  'achievement or verified units.'),
 'target_field_complete_prod_9': ('Finite matched field: prod_9',
                                  'percent',
                                  'stg_shop + stg_target',
                                  'Matched rows with finite field / distinct nonblank shop codes',
                                  'Finite numeric presence only; not assigned demand, sales, target '
                                  'achievement or verified units.'),
 'target_field_complete_prod_10': ('Finite matched field: prod_10',
                                   'percent',
                                   'stg_shop + stg_target',
                                   'Matched rows with finite field / distinct nonblank shop codes',
                                   'Finite numeric presence only; not assigned demand, sales, target '
                                   'achievement or verified units.'),
 'target_field_complete_prod_11': ('Finite matched field: prod_11',
                                   'percent',
                                   'stg_shop + stg_target',
                                   'Matched rows with finite field / distinct nonblank shop codes',
                                   'Finite numeric presence only; not assigned demand, sales, target '
                                   'achievement or verified units.'),
 'target_field_complete_prod_12': ('Finite matched field: prod_12',
                                   'percent',
                                   'stg_shop + stg_target',
                                   'Matched rows with finite field / distinct nonblank shop codes',
                                   'Finite numeric presence only; not assigned demand, sales, target '
                                   'achievement or verified units.'),
 'target_field_complete_prod_13': ('Finite matched field: prod_13',
                                   'percent',
                                   'stg_shop + stg_target',
                                   'Matched rows with finite field / distinct nonblank shop codes',
                                   'Finite numeric presence only; not assigned demand, sales, target '
                                   'achievement or verified units.'),
 'target_field_complete_prod_14': ('Finite matched field: prod_14',
                                   'percent',
                                   'stg_shop + stg_target',
                                   'Matched rows with finite field / distinct nonblank shop codes',
                                   'Finite numeric presence only; not assigned demand, sales, target '
                                   'achievement or verified units.'),
 'target_field_complete_prod_15': ('Finite matched field: prod_15',
                                   'percent',
                                   'stg_shop + stg_target',
                                   'Matched rows with finite field / distinct nonblank shop codes',
                                   'Finite numeric presence only; not assigned demand, sales, target '
                                   'achievement or verified units.'),
 'target_field_complete_prod_16': ('Finite matched field: prod_16',
                                   'percent',
                                   'stg_shop + stg_target',
                                   'Matched rows with finite field / distinct nonblank shop codes',
                                   'Finite numeric presence only; not assigned demand, sales, target '
                                   'achievement or verified units.'),
 'target_field_complete_prod_17': ('Finite matched field: prod_17',
                                   'percent',
                                   'stg_shop + stg_target',
                                   'Matched rows with finite field / distinct nonblank shop codes',
                                   'Finite numeric presence only; not assigned demand, sales, target '
                                   'achievement or verified units.'),
 'target_field_complete_Total': ('Finite matched field: Total',
                                 'percent',
                                 'stg_shop + stg_target',
                                 'Matched rows with finite field / distinct nonblank shop codes',
                                 'Finite numeric presence only; not assigned demand, sales, target '
                                 'achievement or verified units.')}
SCOPE = 'local descriptive snapshot'
PROVENANCE = {'dataset': 'Comprehensive Retail Network Dataset of Bangladesh',
 'contributors': ['Md Mahmudul Hasan Shahin', 'Jannatul Ferdous Swarna', 'Dewan Farid'],
 'version': 1,
 'dataset_doi': '10.17632/mgzvngzng2.1',
 'paper_doi': '10.1016/j.dib.2025.112326',
 'license': 'CC BY 4.0',
 'license_url': 'https://creativecommons.org/licenses/by/4.0/',
 'reported_collection': 'February 2022-October 2024',
 'modifications': 'Independent validation and aggregate projection; original records excluded.'}
APPROVAL = {'schema_version': 1,
 'artifact_sha256': '3a27c78aaedb8e9eb9cc8e70834eb52e2b3da9cfe3df19b6cb5825d7c2aedb1b',
 'approved_scope': 'aggregate_candidate_construction_and_local_testing',
 'publication_authorized': False}
FIELDS = tuple(f'prod_{i}' for i in range(1, 18)) + ('Total',)
METRIC_KEYS = {'metric_id','display_label','numerator','denominator','value','unit','calculation','source','scope','limitation'}

class DashboardDataError(RuntimeError):
    """Fixed, privacy-safe failure."""

class ValidatedCandidate(dict):
    """Internal validated-data marker; not a cryptographic permission boundary."""

def require(ok):
    if not ok:
        raise DashboardDataError('Verified aggregate data is unavailable or invalid.')

def keys(obj, allowed):
    require(type(obj) is dict and set(obj) == set(allowed))

def count(v, maximum=None):
    require(type(v) is int and v >= 0 and (maximum is None or v <= maximum))
    return v

def unique(pairs):
    out = {}
    for k,v in pairs:
        require(k not in out)
        out[k] = v
    return out

def reject_constant(_):
    require(False)

def parse(raw):
    require(type(raw) is bytes and 0 < len(raw) <= 256 * 1024)
    return json.loads(raw, object_pairs_hook=unique, parse_constant=reject_constant)

def validate_payload(obj):
    """Validate structure, metadata, and cross-field arithmetic, not permission."""
    keys(obj, ('schema_version','release_status','metrics','inventory','relationship','provenance'))
    require(type(obj['schema_version']) is int and obj['schema_version'] == 1)
    require(obj['release_status'] == 'candidate_not_published')
    keys(obj['provenance'], PROVENANCE)
    require(type(obj['provenance']['version']) is int and obj['provenance'] == PROVENANCE)
    metrics = obj['metrics']; keys(metrics,SPECS)
    for k,(label,unit,src,calc,lim) in SPECS.items():
        m = metrics[k]; keys(m,METRIC_KEYS)
        expected = {'metric_id':k,'display_label':label,'unit':unit,'source':src,'calculation':calc,'scope':SCOPE,'limitation':lim}
        require(all(m[f] == v for f,v in expected.items()))
        n = count(m['numerator']); d=m['denominator']; v=m['value']
        if unit == 'percent':
            count(d); require(n <= d)
            require(v is None if d == 0 else type(v) is float and math.isfinite(v) and v == n*100/d)
        else:
            require(d is None and type(v) is int and v == n)
    inv=obj['inventory']; keys(inv,('stg_product','stg_target','stg_shop'))
    columns={'stg_product':18,'stg_target':19,'stg_shop':16}
    for k,c in columns.items():
        item=inv[k]; keys(item,('rows','blank_cells','diagnostics') if k=='stg_shop' else ('rows','blank_cells'))
        count(item['rows']); count(item['blank_cells'],item['rows']*c)
    shop=inv['stg_shop']; target=inv['stg_target']; product=inv['stg_product']
    diag=shop['diagnostics']; keys(diag,('coordinate_pairs_in_range','coordinate_pairs_both_blank'))
    good=count(diag['coordinate_pairs_in_range'],shop['rows']); blank=count(diag['coordinate_pairs_both_blank'],shop['rows'])
    require(good+blank<=shop['rows'])
    rel=obj['relationship']; keys(rel,('matched_rows','excluded_blank_target_rows'))
    match=count(rel['matched_rows'],min(shop['rows'],target['rows'])); excluded=count(rel['excluded_blank_target_rows'],target['rows'])
    # This fixed snapshot has no unmatched nonblank keys or join fanout.
    require(match == shop['rows'] and match+excluded == target['rows'])
    complete=count(metrics['target_data_complete_rate']['numerator'],match)
    allblank=count(metrics['matched_target_all_blank_count']['value'],match)
    require(complete+allblank<=match)
    expected={'source_record_count':(sum(x['rows'] for x in inv.values()),None),
              'source_column_count':(sum(columns.values()),None),
              'source_blank_cell_count':(sum(x['blank_cells'] for x in inv.values()),None),
              'recorded_shop_codes':(shop['rows'],None),
              'shop_match_rate':(match,shop['rows']), 'target_match_rate':(match,target['rows']),
              'target_data_complete_rate':(complete,shop['rows']), 'matched_target_all_blank_count':(allblank,None),
              'coordinate_pair_complete_rate':(good,shop['rows'])}
    for k in ('catalogue_sku_count','catalogue_product_count','catalogue_brand_count','catalogue_type_count'):
        expected[k]=(count(metrics[k]['numerator'],product['rows']),None)
    require(all(metrics[k]['numerator']<=metrics['catalogue_sku_count']['numerator'] for k in ('catalogue_product_count','catalogue_brand_count','catalogue_type_count')))
    for f in FIELDS:
        k='target_field_complete_'+f; n=count(metrics[k]['numerator'],match-allblank); require(n>=complete)
        expected[k]=(n,shop['rows'])
    require(set(expected)==set(metrics))
    require(all((metrics[k]['numerator'],metrics[k]['denominator'])==v for k,v in expected.items()))
    return obj

def read_fixed(path, expected):
    require(path.is_file() and not path.is_symlink())
    with path.open('rb') as h:
        raw=h.read(256*1024+1)
    require(len(raw)<=256*1024 and hashlib.sha256(raw).hexdigest()==expected)
    return parse(raw)

def _load(root):
    try:
        root=Path(root)
        approval=read_fixed(root/'data/candidate_approval.json',APPROVAL_SHA256)
        keys(approval,APPROVAL)
        require(type(approval['schema_version']) is int and approval['publication_authorized'] is False and approval==APPROVAL)
        obj=read_fixed(root/'data/aggregates.json',ARTIFACT_SHA256)
        return ValidatedCandidate(validate_payload(obj))
    except Exception:
        raise DashboardDataError('Verified aggregate data is unavailable or invalid.') from None

def load_dashboard_data():
    return _load(ROOT)

def require_candidate(data):
    require(type(data) is ValidatedCandidate and data.get('release_status')=='candidate_not_published')
