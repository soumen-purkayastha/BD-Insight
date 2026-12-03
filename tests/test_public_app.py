import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest
ROOT=Path(__file__).resolve().parents[1]

class PublicAppTests(unittest.TestCase):
    def test_all_views(self):
        t=AppTest.from_file(str(ROOT/'app.py'),default_timeout=40).run()
        for mode in ('Light','Dark','System'):
            t=t.sidebar.radio(key='bd_appearance').set_value(mode).run()
            for page,n in (('Overview',2),('Retail Network & Catalogue',2),('Data Quality',3),('Methodology',0)):
                with self.subTest(mode=mode,page=page):
                    t=next(b for b in t.sidebar.button if b.label==page).click().run()
                    self.assertFalse(t.exception); self.assertFalse(t.error)
                    self.assertEqual(t.session_state['bd_page'],page)
                    self.assertEqual(t.session_state['bd_appearance'],mode)
                    self.assertEqual(len(t.get('plotly_chart')),n)
    def test_search_and_reset(self):
        t=AppTest.from_file(str(ROOT/'app.py'),default_timeout=40).run()
        t=next(b for b in t.sidebar.button if b.label=='Methodology').click().run()
        t=t.text_input(key='bd_metric_query_widget').set_value('zz-no-match-zz').run()
        self.assertFalse(t.exception); self.assertTrue(any('No matching metric' in x.value for x in t.info))
        t=t.button(key='bd_metric_reset').click().run()
        self.assertFalse(t.exception); self.assertEqual(t.session_state['bd_metric_query_saved'],'')

    def test_sort_widget_updates_figures(self):
        import json
        t=AppTest.from_file(str(ROOT/'app.py'),default_timeout=40).run()
        expected={
            'Overview': {
                'default': ['Shop-code matching','Target record linkage','In-range coordinate pairs','Target data completeness'],
                'lowest': ['Target data completeness','In-range coordinate pairs','Target record linkage','Shop-code matching'],
                'highest': ['Shop-code matching','Target record linkage','In-range coordinate pairs','Target data completeness'],
                'label': ['In-range coordinate pairs','Shop-code matching','Target data completeness','Target record linkage']},
            'Retail Network & Catalogue': {
                'default': ['SKU identifiers','Product identifiers','Type labels','Brand labels'],
                'lowest': ['Brand labels','Type labels','Product identifiers','SKU identifiers'],
                'highest': ['SKU identifiers','Product identifiers','Type labels','Brand labels'],
                'label': ['Brand labels','Product identifiers','SKU identifiers','Type labels']}}
        for page, orders in expected.items():
            t=next(b for b in t.sidebar.button if b.label==page).click().run()
            for sort, order in orders.items():
                with self.subTest(page=page,sort=sort):
                    t=t.radio(key='bd_chart_widget_sort').set_value(sort).run()
                    self.assertFalse(t.exception); self.assertFalse(t.error)
                    self.assertEqual(t.session_state['bd_chart_saved_sort'],sort)
                    index=1 if page=='Overview' else 0
                    spec=json.loads(t.get('plotly_chart')[index].proto.spec)
                    self.assertEqual(spec['data'][0]['y'],order)
                    self.assertEqual(spec['layout']['yaxis']['categoryarray'],order)
                    self.assertEqual(spec['layout']['yaxis']['autorange'],'reversed')
            t=t.button(key='bd_chart_reset').click().run()
            self.assertFalse(t.exception); self.assertFalse(t.error)
            self.assertEqual(t.session_state['bd_chart_saved_sort'],'default')
