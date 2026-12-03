import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from scripts import public_data as d
from scripts import dashboard_controls as controls
from scripts import dashboard_charts as charts

class PublicDataTests(unittest.TestCase):
    def setUp(self):
        self.data=d.load_dashboard_data()
    def test_valid(self):
        self.assertEqual(len(self.data['metrics']),31)
        self.assertEqual(self.data,d.load_dashboard_data())
    def test_missing_or_tampered(self):
        for name in ('aggregates.json','candidate_approval.json'):
            for mode in ('missing','tampered'):
                with self.subTest(name=name,mode=mode), tempfile.TemporaryDirectory() as tmp:
                    root=Path(tmp); shutil.copytree(d.ROOT/'data',root/'data')
                    path=root/'data'/name
                    if mode=='missing': path.unlink()
                    else: path.write_bytes(path.read_bytes()+b' ')
                    with self.assertRaises(d.DashboardDataError): d._load(root)
    def test_unknown_fields_and_bad_arithmetic(self):
        for mutation in ('extra','metric_extra','wrong_value','wrong_denominator','boolean_count','bad_provenance','wrong_status','bad_partition','bad_inventory','bad_metadata','missing_metric'):
            with self.subTest(mutation=mutation):
                x=copy.deepcopy(dict(self.data)); m=x['metrics']['shop_match_rate']
                if mutation=='extra': x['raw_records']=[]
                elif mutation=='metric_extra': m['private_id']='synthetic'
                elif mutation=='wrong_value': m['value']=99.0
                elif mutation=='wrong_denominator': m['denominator']=0
                elif mutation=='boolean_count': x['inventory']['stg_shop']['rows']=True
                elif mutation=='bad_provenance': x['provenance']['license']='unknown'
                elif mutation=='wrong_status': x['release_status']='published'
                elif mutation=='bad_partition': x['inventory']['stg_shop']['diagnostics']['coordinate_pairs_both_blank']+=1
                elif mutation=='bad_inventory': x['inventory']['stg_target']['blank_cells']+=1
                elif mutation=='bad_metadata': m['limitation']='unsupported'
                else: del x['metrics']['shop_match_rate']
                with self.assertRaises(d.DashboardDataError): d.validate_payload(x)
    def test_duplicate_nonfinite(self):
        for raw in (b'{"x":1,"x":2}',b'{"x":NaN}',b'{"x":Infinity}'):
            with self.assertRaises(d.DashboardDataError): d.parse(raw)
    def test_unvalidated_rejected(self):
        for data in (dict(self.data),{'publication_authorized':False}):
            with self.assertRaises(d.DashboardDataError): controls.source_rows(data)
            with self.assertRaises(d.DashboardDataError): list(charts.chart_specs(data,'Overview','Light'))
    def test_controls(self):
        self.assertEqual(controls.source_totals(self.data)['rows'],self.data['metrics']['source_record_count']['value'])
        self.assertEqual(len(controls.search_metric_ids(self.data)),31)
        self.assertEqual(controls.search_metric_ids(self.data,'zz-no-match-zz'),())
        self.assertEqual(controls.source_totals(self.data,'stg_shop')['rows'],self.data['inventory']['stg_shop']['rows'])
    def test_chart_matrix(self):
        pages={'Overview':2,'Retail Network & Catalogue':2,'Data Quality':3,'Methodology':0}
        for mode in ('Light','Dark','System'):
            for page,n in pages.items():
                with self.subTest(page=page,mode=mode):
                    figures=list(charts.chart_specs(self.data,page,mode))
                    self.assertEqual(len(figures),n)
                    for _,_,fig,_ in figures: self.assertTrue(fig.to_json())
    def test_filtered_charts(self):
        options={'source':'stg_shop','sort':'highest','source_view':'share','partition_view':'rate','field_view':'count','fields':('prod_1',),'include_total':False}
        for page,n in (('Overview',2),('Retail Network & Catalogue',2),('Data Quality',3)):
            specs=list(charts.chart_specs(self.data,page,'Light',options=options)); self.assertEqual(len(specs),n)
            self.assertTrue(all(fig.to_json() for _,_,fig,_ in specs))
        empty=list(charts.chart_specs(self.data,'Data Quality','Light',options={'fields':[],'include_total':False}))
        self.assertIsNone(empty[-1][2]); self.assertIn('No fields selected',empty[-1][3])

    def test_sort_all_seven_charts(self):
        pages = ('Overview', 'Retail Network & Catalogue', 'Data Quality')
        def rows(fig):
            trace = fig.data[0]
            if trace.type == 'pie':
                return list(zip(trace.labels, trace.values))
            self.assertEqual(tuple(fig.layout.yaxis.categoryarray), tuple(trace.y))
            self.assertEqual(fig.layout.yaxis.autorange, 'reversed')
            return list(zip(trace.y, trace.x))
        def hover_counts(fig):
            trace = fig.data[0]
            if trace.type == 'bar' and trace.customdata is not None:
                return dict(zip(trace.y, map(tuple, trace.customdata)))
            return None
        for mode in ('Light', 'Dark', 'System'):
            for page in pages:
                baseline = {k: f for k, _, f, _ in charts.chart_specs(self.data, page, mode)}
                for sort in ('default', 'label', 'highest', 'lowest'):
                    specs = list(charts.chart_specs(self.data, page, mode, options={'sort': sort}))
                    self.assertEqual({k for k, _, _, _ in specs}, set(baseline))
                    for key, _, fig, detail in specs:
                        with self.subTest(mode=mode, page=page, key=key, sort=sort):
                            base = rows(baseline[key]); actual = rows(fig)
                            # Total is an independent field, never mixed into the component sort.
                            tail = base[-1:] if key == 'field_completeness' else []
                            body = base[:-1] if tail else base
                            if sort == 'label': body = sorted(body, key=lambda r: r[0].casefold())
                            elif sort == 'highest': body = sorted(body, key=lambda r: -r[1])
                            elif sort == 'lowest': body = sorted(body, key=lambda r: r[1])
                            self.assertEqual(actual, body + tail)
                            self.assertEqual(dict(actual), dict(base))
                            # Controlled count pies retain the same chart type; percentage
                            # bars retain exact numerator/denominator pairs in hover data.
                            self.assertEqual(fig.data[0].type, baseline[key].data[0].type)
                            self.assertEqual(hover_counts(fig), hover_counts(baseline[key]))
                            if key in ('evidence_coverage', 'catalogue'):
                                positions = [detail.index(label + ':') for label, _ in actual]
                                self.assertEqual(positions, sorted(positions))
