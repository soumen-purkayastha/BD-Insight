"""BD Insight Aggregate Edition. Verified aggregate candidate; no raw-data access."""
from html import escape
import streamlit as st
from scripts.public_data import DashboardDataError, load_dashboard_data, require_candidate
from scripts.dashboard_charts import render_charts
from scripts import dashboard_charts as charts
from scripts import dashboard_controls as controls

PAGES = ('Overview', 'Retail Network & Catalogue', 'Data Quality', 'Methodology')
CSS = '''
<style>
.bd-brand,.bd-page,.bd-footer{font-family:inherit;line-height:1.5;color:inherit;box-sizing:border-box}
.bd-brand *, .bd-page *, .bd-footer *{box-sizing:border-box}
.bd-brand{display:flex;align-items:center;gap:15px;margin:0 0 12px;flex-wrap:wrap}
.bd-mark{display:grid;place-items:center;background:#163e34;color:#f2d6a2;width:48px;height:48px;font: bold 21px Georgia,serif;border-radius:8px;letter-spacing:-2px}
.bd-word{font-size:22px;font-weight:750;letter-spacing:-.8px;line-height:1.15}
.bd-sub{font-size:13px;opacity:.85}
.bd-edition{margin-left:auto;font-size:13px;max-width:200px;text-align:right;line-height:1.45}
.bd-page{--bd-border:color-mix(in srgb,currentColor 17%,transparent);--bd-surface:color-mix(in srgb,currentColor 4%,transparent);--bd-track:color-mix(in srgb,currentColor 13%,transparent);--bd-accent:#16836d}
.bd-page h1,.bd-page h2,.bd-page h3,.bd-page p{margin:0;padding:0;color:inherit;line-height:inherit}
.bd-page h1{font-family:Georgia,'Times New Roman',serif;font-size:clamp(30px,4vw,49px);font-weight:normal;letter-spacing:-1.8px;line-height:1.12}
.bd-page h2{font-size:21px;font-weight:650;letter-spacing:-.5px;line-height:1.3}
.bd-page h3{font-size:16px;font-weight:650;line-height:1.35}
.bd-page .bd-kicker{font-size:12px;font-weight:650;letter-spacing:1.4px;text-transform:uppercase}
.bd-head{margin:20px 0 25px;display:grid;gap:9px}
.bd-intro{font-size:15px;max-width:780px;opacity:.88}
.bd-hero{display:grid;grid-template-columns:1.55fr 1fr;border-radius:14px;overflow:hidden;background:#142d2a;color:#f8f3e8;border:1px solid #42645a;margin-bottom:22px}
.bd-hero-main{padding:clamp(22px,3.2vw,42px);display:grid;gap:10px;align-content:center;min-width:0}
.bd-hero-aside{padding:clamp(22px,3vw,36px);background:#1c3933;border-left:1px solid #46635a;display:grid;align-content:center;gap:14px}
.bd-hero .bd-kicker{color:#e4c58d}
.bd-big{font-size:clamp(41px,6.3vw,83px);font-weight:650;letter-spacing:-.065em;line-height:1.06;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}
.bd-hero-note{font-size:14px;color:#d9e3d8;max-width:490px}
.bd-hero-row{display:flex;align-items:baseline;justify-content:space-between;gap:12px;border-bottom:1px solid #506d61;padding-bottom:9px;font-size:14px}
.bd-hero-row strong{color:#fff4dc;font-size:21px;font-variant-numeric:tabular-nums;text-align:right}
.bd-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:14px 0 26px}
.bd-grid.four{grid-template-columns:repeat(4,minmax(0,1fr))}
.bd-grid.two{grid-template-columns:repeat(2,minmax(0,1fr))}
.bd-card{background:var(--bd-surface);border:1px solid var(--bd-border);border-radius:10px;padding:18px;min-width:0;display:grid;gap:7px;align-content:start}
.bd-card-label{font-size:14px;font-weight:650}
.bd-number{font-size:clamp(25px,3.2vw,39px);line-height:1.15;font-weight:650;letter-spacing:-1.3px;font-variant-numeric:tabular-nums;overflow-wrap:anywhere}
.bd-note{font-size:13px;opacity:.87;line-height:1.5}
.bd-den{font-size:12px;opacity:.86;font-variant-numeric:tabular-nums}
.bd-section{margin:24px 0 10px;display:grid;gap:5px}
.bd-panel{background:var(--bd-surface);border:1px solid var(--bd-border);border-radius:10px;padding:20px;min-width:0}
.bd-panel h2{margin-bottom:8px}
.bd-split{display:grid;grid-template-columns:1.4fr 1fr;gap:14px;margin:16px 0 24px}
.bd-meter{display:grid;gap:6px;margin:14px 0 17px}
.bd-meter:last-child{margin-bottom:0}
.bd-meter-head{display:flex;align-items:baseline;justify-content:space-between;gap:10px;font-size:14px;font-weight:600}
.bd-meter-head strong{font-variant-numeric:tabular-nums;white-space:nowrap}
.bd-track{height:7px;background:var(--bd-track);border-radius:3px;overflow:hidden}
.bd-fill{display:block;height:100%;background:var(--bd-accent);border-radius:3px}
.bd-callout{border-left:3px solid var(--bd-accent);padding:13px 16px;background:var(--bd-surface);margin:16px 0 20px;font-size:14px}
.bd-callout strong{display:block;margin-bottom:4px}
.bd-tablewrap{overflow-x:auto;border:1px solid var(--bd-border);border-radius:10px;margin:12px 0 20px}
.bd-table{border-collapse:collapse;width:100%;font-size:14px;font-variant-numeric:tabular-nums}
.bd-table th,.bd-table td{padding:12px 15px;border-bottom:1px solid var(--bd-border);text-align:right;vertical-align:top}
.bd-table th:first-child,.bd-table td:first-child{text-align:left}
.bd-table th{background:var(--bd-surface);font-weight:650}
.bd-table tr:last-child td{border-bottom:none}
.bd-doc{display:grid;gap:13px;margin:12px 0 22px}
.bd-docrow{display:grid;grid-template-columns:130px minmax(0,1fr);gap:10px;border-bottom:1px solid var(--bd-border);padding-bottom:10px;font-size:14px;overflow-wrap:anywhere}
.bd-docrow:last-child{border-bottom:none;padding-bottom:0}
.bd-footer{border-top:1px solid color-mix(in srgb,currentColor 20%,transparent);margin:28px 0 4px;padding:15px 0;font-size:13px;opacity:.85}
@media(max-width:900px){.bd-grid.four{grid-template-columns:repeat(2,minmax(0,1fr))}.bd-hero{grid-template-columns:1fr 1fr}.bd-split{grid-template-columns:1fr}}
@media(max-width:600px){.bd-grid,.bd-grid.two,.bd-grid.four{grid-template-columns:1fr}.bd-hero{grid-template-columns:1fr}.bd-hero-aside{border-left:0;border-top:1px solid #46635a}.bd-edition{margin-left:0;text-align:left}.bd-docrow{grid-template-columns:1fr;gap:3px}.bd-table td,.bd-table th{padding:10px}.bd-head{margin-top:10px}.bd-card{padding:15px}}

.bd-page{--bd-border:color-mix(in srgb,currentColor 19%,transparent);--bd-surface:color-mix(in srgb,currentColor 4%,transparent);--bd-accent:var(--primary-color,#176B58)}
.bd-page h1{font-size:clamp(38px,5vw,68px);line-height:1.02;letter-spacing:-2.5px}.bd-page h2{font:normal 27px/1.15 Georgia,serif;letter-spacing:-.7px}.bd-head{margin:12px 0 24px}.bd-page .bd-kicker{font-size:12px;letter-spacing:1.3px}.bd-card,.bd-panel,.bd-tablewrap{border-radius:2px}.bd-panel{padding:24px}.bd-composition{display:grid;grid-template-columns:minmax(0,1.62fr) minmax(0,1fr);gap:16px;margin:16px 0}.bd-editorial-hero{background:#25483b;color:#f9f2e4;padding:26px 30px;min-width:0;border:1px solid #597362;display:grid;align-content:center;gap:12px}.bd-editorial-hero .bd-kicker{color:#e4c896}.bd-editorial-hero .bd-big{font:normal clamp(45px,6vw,90px)/1 Georgia,serif;letter-spacing:-.055em}.bd-editorial-hero h2{font:normal 24px Georgia,serif}.bd-editorial-hero .bd-note{color:#e0e9df}.bd-hero-bottom{display:flex;flex-wrap:wrap;justify-content:space-between;gap:15px;border-top:1px solid #789077;padding-top:16px;margin-top:10px}.bd-hero-bottom strong{display:block;font-size:24px}.bd-catalog-row{display:flex;justify-content:space-between;align-items:baseline;gap:12px;padding:10px 0;border-bottom:1px solid var(--bd-border)}.bd-catalog-row strong{font:normal 29px Georgia,serif}.bd-catalog-row:last-child{border-bottom:0}.bd-mix{display:flex;height:17px;margin:18px 0;overflow:hidden;background:var(--bd-track)}.bd-mix span{min-width:0}.bd-legend{display:grid;grid-template-columns:10px minmax(0,1fr) auto;gap:8px;align-items:center;padding:10px 0;border-bottom:1px solid var(--bd-border);font-size:13px}.bd-swatch{width:9px;height:9px}.bd-stamp{font-size:12px;opacity:.9;border-left:2px solid var(--bd-accent);padding-left:12px}.bd-track{height:8px;border-radius:0}.bd-fill{border-radius:0}.bd-brand{gap:9px}.bd-mark{border-radius:1px}.bd-word{font-size:19px}.bd-sub{font-size:12px}.bd-edition{display:none}.bd-page .bd-accent-title{font-style:italic;color:var(--bd-accent)}
@media(max-width:850px){.bd-composition{grid-template-columns:1fr}.bd-editorial-hero{padding:22px}.bd-page h1{letter-spacing:-1.5px}}
</style>'''


def e(value):
    return escape(str(value), quote=True)


def format_metric(item):
    value = item['value']
    if value is None:
        return 'Unavailable'
    return f'{value:.2f}%' if item['unit'] == 'percent' else f'{value:,}'


def denominator(item):
    if item['denominator'] is None:
        return item['unit']
    return f"{item['numerator']:,} / {item['denominator']:,}"


def brand():
    return ('<div class="bd-brand"><div class="bd-mark" aria-hidden="true">B/I</div>'
            '<div><div class="bd-word">BD / INSIGHT</div><div class="bd-sub">Bangladesh Market Intelligence Platform</div></div>'
            '<div class="bd-edition"><strong>Aggregate edition</strong><br>Historical snapshot</div></div>')


def head(kicker, title, description):
    return f'<header class="bd-head"><p class="bd-kicker">{e(kicker)}</p><h1>{e(title)}</h1><p class="bd-intro">{e(description)}</p></header>'


def section(title, detail=''):
    return f'<div class="bd-section"><h2>{e(title)}</h2><p class="bd-note">{e(detail)}</p></div>'


def card(m, key, label, detail):
    item = m[key]
    return (f'<article class="bd-card"><h3 class="bd-card-label">{e(label)}</h3>'
            f'<div class="bd-number">{e(format_metric(item))}</div>'
            f'<p class="bd-den">{e(denominator(item))}</p><p class="bd-note">{e(detail)}</p></article>')


def grid(m, items, size=''):
    return f'<div class="bd-grid {size}">' + ''.join(card(m, *item) for item in items) + '</div>'


def meter(m, key, label, detail):
    item = m[key]
    value = item['value']
    visual = '' if value is None else f'<div class="bd-track" aria-hidden="true"><span class="bd-fill" style="width:{value:.6f}%"></span></div>'
    return (f'<div class="bd-meter"><div class="bd-meter-head"><span>{e(label)}</span>'
            f'<strong>{e(format_metric(item))}</strong></div>{visual}'
            f'<p class="bd-note">{e(denominator(item))} · {e(detail)}</p></div>')


def note(title, text):
    return f'<aside class="bd-callout"><strong>{e(title)}</strong>{e(text)}</aside>'


def panel(title, body):
    return f'<section class="bd-panel"><h2>{e(title)}</h2>{body}</section>'


def table(headers, rows):
    return ('<div class="bd-tablewrap"><table class="bd-table"><thead><tr>' +
            ''.join(f'<th scope="col">{e(h)}</th>' for h in headers) + '</tr></thead><tbody>' +
            ''.join('<tr>' + ''.join(f'<td>{e(v)}</td>' for v in row) + '</tr>' for row in rows) +
            '</tbody></table></div>')


def overview(data):
    m = data['metrics']
    fmt = lambda key: e(format_metric(m[key]))
    hero = (f'<section class="bd-editorial-hero"><p class="bd-kicker">01 / Recorded retail network</p><div class="bd-big">{fmt("recorded_shop_codes")}</div><h2>Distinct recorded shop codes</h2><p class="bd-note">Exact identifiers, not confirmed unique real-world outlets.</p><div class="bd-hero-bottom"><div><strong>{fmt("source_record_count")}</strong><p class="bd-note">Logical source records</p></div><div><strong>{fmt("shop_match_rate")}</strong><p class="bd-note">Shop-code matching · {e(denominator(m["shop_match_rate"]))}</p></div></div></section>')
    catalogue = ''.join(f'<div class="bd-catalog-row"><span>{e(label)}</span><strong>{fmt(key)}</strong></div>' for key,label in [('catalogue_sku_count','SKU identifiers'),('catalogue_product_count','Product identifiers'),('catalogue_brand_count','Brand labels'),('catalogue_type_count','Type labels')])
    coverage = ''.join(meter(m,*x) for x in (
        ('target_match_rate','Target record linkage','All target rows in denominator'),
        ('coordinate_pair_complete_rate','In-range coordinate pairs','Global numeric bounds only'),
        ('target_data_complete_rate','Target data completeness','All 18 matched fields finite')))
    inv = data['inventory']
    total = m['source_record_count']['value']
    parts = [(inv[k]['rows'], label, color) for k,label,color in [('stg_shop','Shop records','#54866b'),('stg_target','Target records','#b79a65'),('stg_product','Catalogue records','#7697ad')]]
    mix = ''
    if total and sum(n for n,_,_ in parts)==total:
        mix = '<div class="bd-mix" aria-hidden="true">'+''.join(f'<span style="width:{100*n/total:.9f}%;background:{color}"></span>' for n,_,color in parts)+'</div>'
    legend = ''.join(f'<div class="bd-legend"><span class="bd-swatch" style="background:{color}" aria-hidden="true"></span><span>{e(label)}</span><strong>{n:,}</strong></div>' for n,label,color in parts)
    return ('<header class="bd-head"><p class="bd-kicker">Research workspace / 01 · Bangladesh</p><h1>Intelligence,<br><span class="bd-accent-title">with perspective.</span></h1><p class="bd-intro">A verified historical research snapshot of recorded retail network data, independent catalogue identifiers and evidence quality.</p><p class="bd-stamp">Reported collection: February 2022–October 2024 · Schema '+e(data['schema_version'])+' · '+e(len(m))+' validated metrics · Aggregate edition</p></header>'+
            '<div class="bd-composition">'+hero+panel('Catalogue in focus','<p class="bd-note">Independent identifiers and labels</p>'+catalogue+'<p class="bd-note">No verified catalogue-to-target mapping.</p>')+'</div>'+
            '<div class="bd-composition">'+panel('Evidence coverage',coverage)+panel('Source composition','<p class="bd-note">Logical records across three tables</p>'+mix+legend+'<p class="bd-note">Different source grains; not distinct entities.</p>')+'</div>'+note('Research boundary','Historical descriptive aggregates, not live market data, national market size or commercial performance. Only reviewed aggregates are included.'))


def retail(data):
    m, r = data['metrics'], data['relationship']
    return (head('02 / Retail network','Retail network & catalogue','Exact recorded keys and independent catalogue counts. No catalogue-to-target mapping has been verified.') +
            section('Network linkage') + grid(m,(
                ('recorded_shop_codes','Recorded shop codes','Exact identifiers, not confirmed unique outlets'),
                ('shop_match_rate','Shop-code matching','Exact nonblank one-to-one matches'),
                ('target_match_rate','Target record matching','Includes blank-key records in denominator'))) +
            panel('Relationship scope',table(('Relationship measure','Records'),(
                ('Exact matched rows',f"{r['matched_rows']:,}"),('Blank-key target rows excluded from joins',f"{r['excluded_blank_target_rows']:,}"))) + '<p class="bd-note">Excluded rows were retained in the original source snapshot; no individual rows are included here.</p>') +
            section('Independent catalogue counts','Descriptive source identifiers and labels.') + grid(m,(
                ('catalogue_sku_count','SKU identifiers','Distinct exact strings'),('catalogue_product_count','Product identifiers','Distinct exact strings'),
                ('catalogue_brand_count','Brand labels','Distinct source labels'),('catalogue_type_count','Type labels','Distinct source labels')),'four') +
            note('Interpretation boundary','No catalogue-to-target-field mapping has been verified. These counts must not be used to assign product targets.'))


def quality(data):
    m = data['metrics']
    return (head('03 / Data quality','Evidence & data quality','Completeness, missingness and scope of validation. Numeric presence is not economic validity.') +
            section('Completeness checks') + grid(m,(
                ('target_data_complete_rate','Complete matched target data','Finite values across all 18 fields'),
                ('matched_target_all_blank_count','All-blank matched target rows','All 18 fields blank'),
                ('coordinate_pair_complete_rate','In-range coordinate pairs','Not verified geographic membership'))) +
            section('Source structure') + grid(m,(
                ('source_record_count','Source records','Mixed source grains'),('source_column_count','Original source columns','Technical ordinals excluded'),
                ('source_blank_cell_count','Blank source cells','Empty or whitespace-only strings'))) +
            note('Interpretation safeguards','Finite values indicate numeric presence, not economic validity. Coordinate range checks do not establish CRS, country membership or positional accuracy.'))


def methodology(data):
    entries = (('Dataset','Comprehensive Retail Network Dataset of Bangladesh'),('Dataset DOI','10.17632/mgzvngzng2.1'),('Dataset licence','CC BY 4.0'),('Reported collection','February 2022–October 2024'),('Data access','Aggregate snapshot only'))
    docs = '<div class="bd-doc">'+''.join(f'<div class="bd-docrow"><strong>{e(k)}</strong><span>{e(v)}</span></div>' for k,v in entries)+'</div>'
    return (head('04 / Methodology','Research, with provenance.','Traceable definitions and limitations for the verified historical snapshot.') +
            '<div class="bd-split">'+panel('Source attribution',docs+'<p class="bd-note">Source: Md Mahmudul Hasan Shahin; Jannatul Ferdous Swarna; Dewan Farid. Mendeley Data, version 1, 7 April 2025. Independently validated and projected into aggregates; original records excluded. Published counts may use different categories. No affiliation or endorsement is claimed. <a href="https://doi.org/10.17632/mgzvngzng2.1">Dataset</a> · <a href="https://doi.org/10.1016/j.dib.2025.112326">Research article</a> · <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0</a>.</p>')+
            panel('Analytical contract',f'<div class="bd-number">{e(len(data["metrics"]))}</div><p>Validated metric definitions · Schema {e(data["schema_version"])}</p><p class="bd-note">Count metrics use exact integers. Rates use 100 × numerator / denominator; zero denominators are unavailable. Presentation rounds rates to two decimal places.</p>')+'</div>'+
            section('Limits of interpretation')+note('Historical descriptive research','Not live market data or a national census. Actual sales, revenue, profit, market share, target sums, price aggregates, catalogue-linked targets and regional business counts are not supported.')+
            note('Data access and release','No raw-record browsing, individual shop identifiers, exact locations or raw-data export. Original software: MIT; dataset-derived material: CC BY 4.0. Third-party components retain their own licences.'))


def _remember_widget(widget_key, saved_key):
    st.session_state[saved_key] = st.session_state[widget_key]


def _reset_source():
    st.session_state['bd_source_saved'] = controls.ALL_SOURCES


def _reset_metrics():
    st.session_state['bd_metric_query_saved'] = ''
    st.session_state['bd_metric_saved'] = controls.ALL_METRICS


def source_explorer(data):
    st.markdown('### Source explorer')
    st.caption('Selection applies only to this source inventory view. Global KPIs and existing charts retain their original scope. Blank cells are not affected rows.')
    saved = controls.normalize_source(st.session_state.get('bd_source_saved'))
    st.session_state['bd_source_saved'] = saved
    st.session_state['bd_source_widget'] = saved
    labels = {controls.ALL_SOURCES: 'All sources', **dict(controls.SOURCE_LABELS)}
    selected = st.selectbox('Source table', controls.SOURCE_OPTIONS,
                            format_func=labels.__getitem__, key='bd_source_widget',
                            on_change=_remember_widget, args=('bd_source_widget', 'bd_source_saved'))
    st.button('Reset source view', key='bd_source_reset', on_click=_reset_source)
    rows = controls.source_rows(data, selected)
    totals = controls.source_totals(data, selected)
    left, right = st.columns(2)
    left.metric('Selected source records', f"{totals['rows']:,}")
    right.metric('Selected blank cells', f"{totals['blank_cells']:,}")
    st.html('<div class="bd-page">' + table(('Source table', 'Records', 'Blank cells'),
            [(r['label'], f"{r['rows']:,}", f"{r['blank_cells']:,}") for r in rows]) + '</div>')
    st.caption('Historical snapshot; mixed source grains, not distinct businesses or customers.')


def metric_explorer(data):
    st.markdown('### Find a metric definition')
    st.session_state['bd_metric_query_widget'] = st.session_state.get('bd_metric_query_saved', '')
    query = st.text_input('Search definitions', key='bd_metric_query_widget',
                          placeholder='Metric ID, label, source, calculation or limitation',
                          on_change=_remember_widget,
                          args=('bd_metric_query_widget', 'bd_metric_query_saved'))
    st.button('Clear metric search and selection', key='bd_metric_reset', on_click=_reset_metrics)
    matched = controls.search_metric_ids(data, query)
    selected = controls.normalize_metric(st.session_state.get('bd_metric_saved'), matched)
    st.session_state['bd_metric_saved'] = selected
    st.caption(f'{len(matched)} of {len(data["metrics"])} metric definitions match.')
    if not matched:
        st.info('No matching metric definitions. Clear the search or try another term.')
        return
    st.session_state['bd_metric_widget'] = selected
    def metric_label(key):
        return 'All matching definitions' if key == controls.ALL_METRICS else data['metrics'][key]['display_label']
    selected = st.selectbox('Metric definition', (controls.ALL_METRICS,) + matched,
                            format_func=metric_label, key='bd_metric_widget',
                            on_change=_remember_widget, args=('bd_metric_widget', 'bd_metric_saved'))
    with st.expander('Metric definitions and calculation details', expanded=True):
        for key in controls.visible_metric_ids(matched, selected):
            item = data['metrics'][key]
            st.markdown('**' + item['display_label'] + ' — ' + format_metric(item) + '**')
            st.caption('Metric ID: ' + key)
            st.caption(f"Source: {item['source']} | Unit: {item['unit']}")
            st.caption('Scope: ' + item['scope'])
            st.write(item['calculation'])
            st.caption(f"Numerator: {item['numerator']:,}" +
                       (f" | Denominator: {item['denominator']:,}" if item['denominator'] is not None else ''))
            st.caption('Limitation: ' + item['limitation'])
            st.divider()


RENDER = dict(zip(PAGES,(overview,retail,quality,methodology)))
FOOTER = '<footer class="bd-footer bd-footer-premium" aria-label="BD Insight credits and licensing">\n  <div class="bd-footer-grid">\n    <section class="bd-footer-identity" aria-label="BD Insight identity">\n      <div class="bd-footer-wordmark">BD <span>/</span> INSIGHT</div>\n      <div class="bd-footer-subtitle">Bangladesh Market Intelligence Platform</div>\n      <p class="bd-footer-tagline">Making sense of complex market data.</p>\n    </section>\n    <section class="bd-footer-credit" aria-label="Developer credit and licensing">\n      <div class="bd-footer-eyebrow">Designed &amp; developed by</div>\n      <div class="bd-footer-name">Soumen Purkayastha</div>\n      <p class="bd-footer-license">Software licence: <a href="https://opensource.org/license/mit" target="_blank" rel="noopener noreferrer">MIT</a><span class="bd-footer-license-sep" aria-hidden="true"> · </span><span class="bd-footer-dataset">Dataset licence: <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener noreferrer">CC BY 4.0</a></span></p>\n    </section>\n  </div>\n  <div class="bd-footer-bottom">\n    <span>© 2026 Soumen Purkayastha · Original software</span>\n    <nav aria-label="Source references"><a href="https://doi.org/10.17632/mgzvngzng2.1" target="_blank" rel="noopener noreferrer">Data attribution</a><a href="https://doi.org/10.1016/j.dib.2025.112326" target="_blank" rel="noopener noreferrer">Research source</a></nav>\n  </div>\n  <div class="bd-footer-small">Full attribution: Methodology in the sidebar.</div>\n</footer>'


def select_page(page):
    if st.session_state.get('bd_page') != page:
        st.session_state['bd_nav_seq'] = st.session_state.get('bd_nav_seq', 0) + 1
        st.session_state['bd_scroll_pending'] = True

    st.session_state['bd_page'] = page


# Dashboard-owned palette; static scroll script is confined to navigation footer.
THEME_PALETTES = {
    'Light': ('#F6F3ED', '#EAE5DB', '#243832', "#355E4E", '#FFFFFF', '#4B6055', '#65766B'),
    'Dark': ('#202B28', '#364940', '#F1EEE5', '#91B8A3', '#172D25', '#C1CDC3', '#81958A'),
}


def appearance_css(mode):
    def palette(name):
        bg, side, fg, accent, on_accent, muted, border = THEME_PALETTES[name]
        return f"""
:root, [data-testid="stAppViewContainer"], [data-testid="stApp"], [data-testid="stSidebar"] {{
 --bd-bg:{bg}; --bd-side:{side}; --bd-fg:{fg}; --bd-primary:{accent};
 --bd-on-primary:{on_accent}; --bd-muted:{muted}; --bd-outline:{border};
 --background-color:{bg}; --secondary-background-color:{side}; --text-color:{fg}; --primary-color:{accent};
 color-scheme:{name.lower()};
}}
"""
    rules = """
[data-testid="stApp"], [data-testid="stAppViewContainer"], [data-testid="stMain"], [data-testid="stHeader"] {background:var(--bd-bg)!important;color:var(--bd-fg)!important}
[data-testid="stSidebar"], [data-testid="stSidebarContent"] {background:var(--bd-side)!important;color:var(--bd-fg)!important}
.bd-page,.bd-brand,.bd-footer,[data-testid="stMarkdownContainer"],[data-testid="stRadio"],[data-testid="stWidgetLabel"],[data-testid="stExpander"], [data-testid="stCaptionContainer"] {color:var(--bd-fg)!important}
[data-testid="stCaptionContainer"] p {color:var(--bd-muted)!important}
.bd-page {--bd-accent:var(--bd-primary)!important}
[data-testid="stSidebar"] button[kind="primary"], [data-testid="stSidebar"] button[data-testid="stBaseButton-primary"] {background:var(--bd-primary)!important;color:var(--bd-on-primary)!important;border-color:var(--bd-primary)!important}
[data-testid="stSidebar"] button[kind="secondary"], [data-testid="stSidebar"] button[data-testid="stBaseButton-secondary"] {background:transparent!important;color:var(--bd-fg)!important;border-color:var(--bd-outline)!important}
[data-testid="stSidebar"] button p {color:inherit!important}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {color:inherit!important}
[data-testid="stRadio"] label, [data-testid="stRadio"] label p {color:var(--bd-fg)!important}
[data-testid="stRadio"] input:checked + div {border-color:var(--bd-primary)!important;background:var(--bd-primary)!important}
[data-testid="stExpander"] details, [data-testid="stExpander"] summary {background:var(--bd-bg)!important;color:var(--bd-fg)!important;border-color:var(--bd-outline)!important}
[data-testid="stHeader"] button, [data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] button {color:var(--bd-fg)!important}
/* Day 5: native control contrast, independent of the native menu theme. */
[data-testid="stMain"] [data-testid="stButton"] button {background:var(--bd-side)!important;color:var(--bd-fg)!important;border:1px solid var(--bd-outline)!important}
[data-testid="stMain"] [data-testid="stButton"] button p,
[data-testid="stMain"] [data-testid="stButton"] button [data-testid="stMarkdownContainer"] {color:inherit!important;opacity:1!important}
[data-testid="stMain"] [data-testid="stButton"] button:hover {border-color:var(--bd-primary)!important}
[data-testid="stButton"] button:focus-visible {outline:2px solid var(--bd-primary)!important;outline-offset:2px}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {color:var(--bd-muted)!important;opacity:1!important}
[data-testid="stTextInput"] [data-baseweb="input"], [data-testid="stTextInput"] [data-baseweb="base-input"],
[data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stMultiSelect"] [data-baseweb="select"] > div {background:var(--bd-side)!important;color:var(--bd-fg)!important;border-color:var(--bd-outline)!important}
[data-testid="stTextInput"] input, [data-testid="stSelectbox"] input, [data-testid="stMultiSelect"] input {background:transparent!important;color:var(--bd-fg)!important;caret-color:var(--bd-fg)!important}
[data-testid="stTextInput"] input::placeholder, [data-testid="stMultiSelect"] input::placeholder {color:var(--bd-muted)!important;opacity:1!important}
[data-testid="stSelectbox"] [data-baseweb="select"] svg, [data-testid="stMultiSelect"] [data-baseweb="select"] svg {color:var(--bd-fg)!important;fill:currentColor!important}
[data-baseweb="popover"] [role="listbox"], [data-baseweb="popover"] [role="option"] {background:var(--bd-side)!important;color:var(--bd-fg)!important}
[data-baseweb="popover"] [role="option"]:hover, [data-baseweb="popover"] [role="option"][aria-selected="true"] {background:var(--bd-bg)!important;color:var(--bd-fg)!important}
[data-testid="stMultiSelect"] [data-baseweb="tag"] {background:var(--bd-primary)!important;color:var(--bd-on-primary)!important}
[data-testid="stMultiSelect"] [data-baseweb="tag"] span, [data-testid="stMultiSelect"] [data-baseweb="tag"] svg {color:inherit!important}
[data-testid="stRadio"] input:not(:checked) + div {background:var(--bd-bg)!important;border-color:var(--bd-outline)!important}
[data-testid="stCheckbox"] label, [data-testid="stCheckbox"] label p {color:var(--bd-fg)!important}
/* Day 5 follow-up: consistent native widget surfaces and interaction feedback. */
/* Cover the control shell and nested BaseWeb surfaces, not the field label. */
:is([data-testid="stSelectbox"], [data-testid="stMultiSelect"]) [data-baseweb="select"] {
 background-color:var(--bd-side)!important;color:var(--bd-fg)!important;border-radius:8px;
}
:is([data-testid="stSelectbox"], [data-testid="stMultiSelect"]) [data-baseweb="select"] div:not([data-baseweb="tag"]):not([data-baseweb="tag"] *) {
 color:var(--bd-fg)!important;
}
:is([data-testid="stSelectbox"], [data-testid="stMultiSelect"]) [data-baseweb="select"] > div {
 background-color:var(--bd-side)!important;border-color:var(--bd-outline)!important;
}
:is([data-testid="stSelectbox"], [data-testid="stMultiSelect"]) [data-baseweb="select"] :is(input,[role="combobox"]) {
 background-color:transparent!important;color:var(--bd-fg)!important;-webkit-text-fill-color:var(--bd-fg)!important;
}
[data-testid="stTextInput"] :is([data-baseweb="input"],[data-baseweb="base-input"]) {background-color:var(--bd-side)!important;color:var(--bd-fg)!important}
[data-testid="stTextInput"] :is([data-baseweb="input"],[data-baseweb="base-input"]) div {background-color:transparent!important;color:var(--bd-fg)!important}
[data-testid="stTextInput"] input {color:var(--bd-fg)!important;-webkit-text-fill-color:var(--bd-fg)!important;cursor:text}
[data-testid="stTextInput"] input::placeholder {-webkit-text-fill-color:var(--bd-muted)!important;color:var(--bd-muted)!important;opacity:1!important}
[data-testid="stMultiSelect"] [data-baseweb="tag"] {background-color:var(--bd-primary)!important;color:var(--bd-on-primary)!important}
[data-testid="stMultiSelect"] [data-baseweb="tag"] * {color:var(--bd-on-primary)!important}
:is([data-baseweb="popover"],[data-baseweb="menu"],[data-testid="stSelectboxVirtualDropdown"]) :is([role="listbox"],[role="option"]) {background-color:var(--bd-side)!important;color:var(--bd-fg)!important}
:is([data-baseweb="popover"],[data-baseweb="menu"],[data-testid="stSelectboxVirtualDropdown"]) [role="option"] * {color:inherit!important;background-color:transparent!important}
:is([data-baseweb="popover"],[data-baseweb="menu"],[data-testid="stSelectboxVirtualDropdown"]) [role="option"]:is(:hover,[aria-selected="true"]) {background-color:var(--bd-bg)!important;color:var(--bd-fg)!important;box-shadow:inset 3px 0 var(--bd-primary)}
/* Hover feedback stays within interactive UI elements; charts retain native Plotly behavior. */
:is(button,[role="button"],summary,a[href],[role="option"],[role="menuitem"]):not(:disabled):not([aria-disabled="true"]),
:is([data-testid="stRadio"],[data-testid="stCheckbox"]) label:has(input:not(:disabled)),
:is([data-testid="stSelectbox"],[data-testid="stMultiSelect"]) [data-baseweb="select"]:not(:has(input:disabled)):not(:has([aria-disabled="true"])) {cursor:pointer!important}
:is([data-testid="stRadio"],[data-testid="stCheckbox"]) label:has(input:not(:disabled)) * {cursor:pointer!important}
[data-testid="stSelectbox"] [data-baseweb="select"] input:not(:disabled) {cursor:pointer!important}
[data-testid="stMultiSelect"] [data-baseweb="select"] input:not(:disabled) {cursor:text!important}
[data-testid="stMultiSelect"] [data-baseweb="tag"] :is([role="button"],button,[aria-label="Remove"]):not(:disabled):not([aria-disabled="true"]) {cursor:pointer!important}
:is([data-testid="stMain"],[data-testid="stSidebar"]) button:not(:disabled):not([aria-disabled="true"]):hover {border-color:var(--bd-primary)!important;box-shadow:0 0 0 1px var(--bd-primary)!important;filter:brightness(1.05)}
[data-testid="stExpander"] summary:hover {box-shadow:inset 0 0 0 1px var(--bd-primary)!important}
:is([data-testid="stRadio"],[data-testid="stCheckbox"]) label:has(input:not(:disabled)):hover {background-color:color-mix(in srgb,var(--bd-primary) 13%,transparent)!important;border-radius:5px;box-shadow:0 0 0 2px color-mix(in srgb,var(--bd-primary) 25%,transparent)}
:is([data-testid="stSelectbox"],[data-testid="stMultiSelect"]) [data-baseweb="select"]:not(:has(input:disabled)):not(:has([aria-disabled="true"])):hover,
[data-testid="stTextInput"] [data-baseweb="input"]:not(:has(input:disabled)):hover {box-shadow:0 0 0 1px var(--bd-primary)!important;border-radius:8px}
:is(button,[role="button"],summary,a[href],[role="option"],input):not(:disabled):focus-visible {outline:2px solid var(--bd-primary)!important;outline-offset:2px}
:is([data-testid="stSelectbox"],[data-testid="stMultiSelect"]) [data-baseweb="select"]:focus-within,
[data-testid="stTextInput"] [data-baseweb="input"]:focus-within,
:is([data-testid="stRadio"],[data-testid="stCheckbox"]) label:has(input:focus-visible) {outline:2px solid var(--bd-primary)!important;outline-offset:2px}
:is(button,input,[role="button"],[role="option"]):is(:disabled,[aria-disabled="true"]) {cursor:not-allowed!important}
/* Day 5: final select control and sidebar toggle contrast. */
:is([data-testid="stSelectbox"], [data-testid="stMultiSelect"]) [data-baseweb="select"] > div:not([data-baseweb="tag"]) {
 background:var(--bd-side)!important;color:var(--bd-fg)!important;border-color:var(--bd-outline)!important;
}
:is([data-testid="stSelectbox"], [data-testid="stMultiSelect"]) [data-baseweb="select"] > div div:not([data-baseweb="tag"]):not([data-baseweb="tag"] *) {
 background-color:transparent!important;color:var(--bd-fg)!important;
}
:is([data-testid="stSelectbox"], [data-testid="stMultiSelect"]) [data-baseweb="select"] :is(svg,path):not([data-baseweb="tag"] *) {
 color:var(--bd-fg)!important;fill:currentColor!important;
}
:is([data-testid="stSidebarCollapseButton"],[data-testid="stSidebarCollapsedControl"],[data-testid="stExpandSidebarButton"]) ,
:is([data-testid="stSidebarCollapseButton"],[data-testid="stSidebarCollapsedControl"],[data-testid="stExpandSidebarButton"]) :is(button,[role="button"]),
[data-testid="stSidebarHeader"] button {
 color:var(--bd-fg)!important;opacity:1!important;cursor:pointer!important;
}
:is([data-testid="stSidebarCollapseButton"],[data-testid="stSidebarCollapsedControl"],[data-testid="stExpandSidebarButton"]) :is(span,svg,path),
[data-testid="stSidebarHeader"] button :is(span,svg,path) {
 color:var(--bd-fg)!important;opacity:1!important;cursor:pointer!important;
}
:is([data-testid="stSidebarCollapseButton"],[data-testid="stSidebarCollapsedControl"],[data-testid="stExpandSidebarButton"]) :is(svg,path),
[data-testid="stSidebarHeader"] button :is(svg,path) {fill:currentColor!important}
:is([data-testid="stSidebarCollapseButton"],[data-testid="stSidebarCollapsedControl"],[data-testid="stExpandSidebarButton"]):hover,
[data-testid="stSidebarHeader"] button:hover {background-color:var(--bd-side)!important;border-radius:5px;box-shadow:0 0 0 1px var(--bd-primary)!important}
"""
    chosen = palette(mode) if mode in THEME_PALETTES else palette('Light') + '@media (prefers-color-scheme: dark){' + palette('Dark') + '}'

    extra_overrides = """
/* D5_S04_C02C_VISIBILITY_ONLY */
/* Keep sidebar collapse/expand controls visible */
[data-testid="stSidebarCollapseButton"] button,
[data-testid="collapsedControl"] button,
button[kind="header"] {
  opacity: 1 !important;
  visibility: visible !important;
  color: var(--bd-fg) !important;
  border: 1px solid var(--bd-outline) !important;
  background: var(--bd-side) !important;
  cursor: pointer !important;
}
[data-testid="stSidebarCollapseButton"] button:hover,
[data-testid="collapsedControl"] button:hover,
button[kind="header"]:hover {
  background: color-mix(in srgb, var(--bd-bg) 88%, var(--bd-primary)) !important;
  border-color: var(--bd-primary) !important;
}

/* Make selectboxes readable and clearly clickable */
[data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
  background: var(--bd-side) !important;
  color: var(--bd-fg) !important;
  border: 1px solid var(--bd-outline) !important;
  cursor: pointer !important;
  box-shadow: none !important;
}
[data-testid="stSelectbox"] [data-baseweb="select"] input,
[data-testid="stSelectbox"] [data-baseweb="select"] div,
[data-testid="stSelectbox"] [data-baseweb="select"] span {
  color: var(--bd-fg) !important;
  cursor: pointer !important;
}
[data-testid="stSelectbox"] svg {
  fill: var(--bd-fg) !important;
}
[data-testid="stSelectbox"] [data-baseweb="select"] > div:hover,
[data-testid="stSelectbox"] div[data-baseweb="select"] > div:hover {
  border-color: var(--bd-primary) !important;
  background: color-mix(in srgb, var(--bd-side) 92%, var(--bd-primary)) !important;
}

/* Dropdown menu and options */
div[role="listbox"],
ul[role="listbox"] {
  background: var(--bd-bg) !important;
  color: var(--bd-fg) !important;
  border: 1px solid var(--bd-outline) !important;
}
div[role="option"],
li[role="option"] {
  background: var(--bd-bg) !important;
  color: var(--bd-fg) !important;
  cursor: pointer !important;
}
div[role="option"]:hover,
li[role="option"]:hover {
  background: color-mix(in srgb, var(--bd-bg) 88%, var(--bd-primary)) !important;
  color: var(--bd-fg) !important;
}
/* Source table dropdown only */
.st-key-bd_source_widget [role="group"] {
    background: var(--bd-side) !important;
    color: var(--bd-fg) !important;
}

.st-key-bd_source_widget [role="group"] button {
    background: transparent !important;
    color: var(--bd-fg) !important;
}
/* Target component fields dropdown only */
.st-key-bd_chart_widget_fields [role="group"] {
    background: var(--bd-side) !important;
    color: var(--bd-fg) !important;
}

.st-key-bd_chart_widget_fields input {
    color: var(--bd-fg) !important;
    background: transparent !important;
}

.st-key-bd_chart_widget_fields input::placeholder {
    color: var(--bd-muted) !important;
    opacity: 1 !important;
}

.st-key-bd_chart_widget_fields [role="group"] button {
    background: transparent !important;
    color: var(--bd-fg) !important;
}
"""
    if mode == 'Light':
        extra_overrides += """
/* Day 6: Methodology Light-mode contrast correction */
.st-key-bd_metric_query_widget [role="group"],
.st-key-bd_metric_widget [role="group"],
.st-key-bd_metric_query_widget [data-baseweb="input"],
.st-key-bd_metric_query_widget [data-baseweb="base-input"],
.st-key-bd_metric_widget [data-baseweb="select"],
.st-key-bd_metric_widget [data-baseweb="select"] > div {
    background: #EAE5DB !important;
    color: #243832 !important;
    border-color: #65766B !important;
}

.st-key-bd_metric_query_widget input,
.st-key-bd_metric_widget input {
    background: transparent !important;
    color: #243832 !important;
    -webkit-text-fill-color: #243832 !important;
}


.st-key-bd_metric_query_widget input::placeholder {
    color: #4B6055 !important;
    -webkit-text-fill-color: #4B6055 !important;
    opacity: 1 !important;
}

/* Day 6: Search definitions inner surface correction */
.st-key-bd_metric_query_widget [role="group"],
.st-key-bd_metric_query_widget [role="group"] div,
.st-key-bd_metric_query_widget [data-baseweb="input"],
.st-key-bd_metric_query_widget [data-baseweb="input"] div,
.st-key-bd_metric_query_widget [data-baseweb="base-input"],
.st-key-bd_metric_query_widget [data-baseweb="base-input"] div,
.st-key-bd_metric_query_widget [data-testid="stTextInputRootElement"],
.st-key-bd_metric_query_widget input {
    background: #EAE5DB !important;
    background-color: #EAE5DB !important;
    color: #243832 !important;
    border-color: #65766B !important;
}


.st-key-bd_metric_widget [role="group"] button {
    background: transparent !important;
    color: #243832 !important;
}
"""

    visual_refinement = '\n/* Public visual refinement: compact responsive credits, native state indicators. */\n.bd-footer.bd-footer-premium {opacity:1; width:90%; margin:28px auto 8px; padding:20px clamp(18px,2.4vw,30px) 15px; border:1px solid var(--bd-outline); border-top:2px solid var(--bd-primary); border-radius:14px; background:color-mix(in srgb,var(--bd-bg) 87%,var(--bd-side)); color:var(--bd-fg); font-size:13px; line-height:1.45; container-type:inline-size; container-name:bdcredits;}\n.bd-footer-premium .bd-footer-grid {display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); align-items:center; gap:clamp(16px,2.5vw,32px);}\n.bd-footer-premium .bd-footer-grid > section {min-width:0; overflow-wrap:anywhere;}\n.bd-footer-premium .bd-footer-credit {border-inline-start:1px solid color-mix(in srgb,var(--bd-outline) 55%,transparent); padding-inline-start:clamp(16px,2.5vw,32px);}\n.bd-footer-premium .bd-footer-wordmark {font-size:clamp(25px,2.4vw,34px); line-height:1.12; letter-spacing:-.045em; font-weight:750; color:var(--bd-fg); margin:0 0 6px;}\n.bd-footer-premium .bd-footer-wordmark span {color:var(--bd-primary);}\n.bd-footer-premium .bd-footer-subtitle {font-size:14px; font-weight:600; line-height:1.4;}\n.bd-footer-premium .bd-footer-tagline {font-size:13px; font-style:italic; color:var(--bd-muted); margin:4px 0 0;}\n.bd-footer-premium .bd-footer-eyebrow {font-size:10px; letter-spacing:.10em; text-transform:uppercase; font-weight:700; color:var(--bd-muted); margin:0 0 5px;}\n.bd-footer-premium .bd-footer-name {font-weight:650; font-size:18px; line-height:1.3; letter-spacing:-.02em; overflow-wrap:anywhere;}\n.bd-footer-premium .bd-footer-license {font-size:13px; color:var(--bd-muted); margin:6px 0 0; line-height:1.5;}\n.bd-footer-premium .bd-footer-dataset {display:inline;}\n.bd-footer-premium a {color:var(--bd-primary)!important; text-decoration:underline; text-decoration-color:color-mix(in srgb,var(--bd-primary) 50%,transparent); text-underline-offset:3px; font-weight:650;}\n.bd-footer-premium a:hover {text-decoration-color:var(--bd-primary);}\n.bd-footer-premium .bd-footer-bottom {display:flex; align-items:baseline; justify-content:space-between; gap:6px 18px; flex-wrap:wrap; font-size:12px; color:var(--bd-muted); border-top:1px solid color-mix(in srgb,var(--bd-outline) 55%,transparent); margin-top:14px; padding-top:11px;}\n.bd-footer-premium nav {display:flex; flex-wrap:wrap; align-items:baseline; gap:6px 14px;}\n.bd-footer-premium nav a + a {border-inline-start:1px solid var(--bd-outline); padding-inline-start:14px;}\n.bd-footer-premium .bd-footer-small {text-align:end; font-size:11px; color:var(--bd-muted); margin:6px 0 0;}\n@container bdcredits (max-width:620px) {.bd-footer-premium .bd-footer-grid {grid-template-columns:1fr; gap:12px;} .bd-footer-premium .bd-footer-credit {border-inline-start:0; padding-inline-start:0; border-top:1px solid color-mix(in srgb,var(--bd-outline) 55%,transparent); padding-top:12px;} .bd-footer-premium .bd-footer-bottom {align-items:flex-start; flex-direction:column;} .bd-footer-premium .bd-footer-small {text-align:start;}}\n@media (max-width:700px) {.bd-footer.bd-footer-premium {width:100%; padding:16px 14px 13px; margin-top:20px;} .bd-footer-premium .bd-footer-grid {grid-template-columns:1fr; gap:12px;} .bd-footer-premium .bd-footer-credit {border-inline-start:0; padding-inline-start:0; border-top:1px solid color-mix(in srgb,var(--bd-outline) 55%,transparent); padding-top:12px;} .bd-footer-premium .bd-footer-bottom {align-items:flex-start; flex-direction:column;} .bd-footer-premium .bd-footer-small {text-align:start;}}\n/* Streamlit 1.67 native radio labels have a hidden input and a circle/text row. */\n[data-testid="stRadio"] [data-testid="stRadioOption"]:not([data-disabled]) > div:last-child > div:first-child {background:var(--bd-bg)!important; border:1.5px solid var(--bd-outline)!important; border-radius:50%;}\n[data-testid="stRadio"] [data-testid="stRadioOption"]:not([data-disabled]):is([data-selected],:has(input:checked)) > div:last-child > div:first-child {background:var(--bd-primary)!important; border-color:var(--bd-primary)!important;}\n[data-testid="stRadio"] [data-testid="stRadioOption"]:not([data-disabled]):is([data-selected],:has(input:checked)) > div:last-child > div:first-child > div {background:var(--bd-on-primary)!important;}\n[data-testid="stRadio"] [data-testid="stRadioOption"]:not([data-disabled]):not([data-selected]):not(:has(input:checked)) > div:last-child > div:first-child > div {background:transparent!important;}\n[data-testid="stRadio"] [data-testid="stRadioOption"]:not([data-disabled]):hover > div:last-child > div:first-child {border-color:var(--bd-primary)!important;}\n[data-testid="stCheckbox"] label:not([data-disabled]) > div:has(+ [data-testid="stWidgetLabel"]) {background:var(--bd-bg)!important; border:1.5px solid var(--bd-outline)!important;}\n[data-testid="stCheckbox"] label:not([data-disabled]):is([data-selected],:has(input:checked)) > div:has(+ [data-testid="stWidgetLabel"]) {background:var(--bd-primary)!important; border-color:var(--bd-primary)!important;}\n[data-testid="stCheckbox"] label:not([data-disabled]):is([data-selected],:has(input:checked)) > div:has(+ [data-testid="stWidgetLabel"]) svg {color:var(--bd-on-primary)!important; stroke:var(--bd-on-primary)!important;}\n[data-testid="stCheckbox"] label:not([data-disabled]):is([data-selected],:has(input:checked)) > div:has(+ [data-testid="stWidgetLabel"]) svg polyline {stroke:var(--bd-on-primary)!important;}\n/* Keep existing native controls and explicit focus feedback. */\n[data-testid="stMultiSelect"] [data-baseweb="tag"] {background:var(--bd-primary)!important;color:var(--bd-on-primary)!important;}\n[data-testid="stMultiSelect"] [data-baseweb="tag"] * {color:var(--bd-on-primary)!important;}\n:is([data-testid="stRadioOption"],[data-testid="stCheckbox"] label):is([data-focus-visible],:has(input:focus-visible)),\n:is([data-testid="stSelectbox"],[data-testid="stMultiSelect"]) [data-baseweb="select"]:focus-within,\n[data-testid="stTextInput"] [data-baseweb="input"]:focus-within,\n.bd-footer-premium a:focus-visible {outline:2px solid var(--bd-primary)!important; outline-offset:3px; border-radius:4px;}\n'
    return '<style>' + chosen + rules + extra_overrides + visual_refinement + '</style>'



def _reset_chart_controls():
    for key, value in charts.CHART_DEFAULTS.items():
        st.session_state['bd_chart_saved_' + key] = value


def chart_controls(page):
    """Page-specific controls with persistent state independent of widget lifetime."""
    saved = charts.normalize_chart_options({
        key: st.session_state.get('bd_chart_saved_' + key, value)
        for key, value in charts.CHART_DEFAULTS.items()
    })
    for key, value in saved.items():
        st.session_state['bd_chart_saved_' + key] = value
    def widget(key, kind, label, choices=None, labels=None):
        saved_key = 'bd_chart_saved_' + key
        widget_key = 'bd_chart_widget_' + key
        st.session_state[widget_key] = list(saved[key]) if kind == 'multiselect' else saved[key]
        kwargs = dict(key=widget_key, on_change=_remember_widget, args=(widget_key, saved_key))
        if kind == 'checkbox':
            return st.checkbox(label, **kwargs)
        if kind == 'multiselect':
            return st.multiselect(label, choices, **kwargs)
        return st.radio(label, choices, format_func=labels.__getitem__, horizontal=True, **kwargs)
    with st.expander('Chart controls', expanded=True):
        st.caption('Applies only to supported charts below, not global KPIs or the source inventory explorer. Preferences persist across pages.')
        st.button('Reset chart controls', key='bd_chart_reset', on_click=_reset_chart_controls)
        widget('sort', 'radio', 'Chart sorting', charts.SORT_OPTIONS,
               {'default':'Default','label':'Label','highest':'Highest first','lowest':'Lowest first'})
        if page in ('Overview', 'Data Quality'):
            widget('source', 'radio', 'Chart source', ('all',) + tuple(k for k, _ in charts.TABLES),
                   {'all':'All sources', **dict(charts.TABLES)})
        if page == 'Overview':
            widget('source_view', 'radio', 'Source composition view', ('count','share'),
                   {'count':'Records','share':'Share of all source records'})
        if page in ('Retail Network & Catalogue', 'Data Quality'):
            widget('partition_view', 'radio', 'Partition view', ('count','rate'),
                   {'count':'Record count','rate':'Percentage'})
        if page == 'Data Quality':
            st.caption('Target component fields are source labels, not mapped catalogue products. Total is independent.')
            widget('fields', 'multiselect', 'Target component fields', charts.FIELDS[:-1])
            widget('include_total', 'checkbox', 'Include independent Total field')
            widget('field_view', 'radio', 'Field completeness view', ('count','rate'),
                   {'count':'Finite record count','rate':'Completeness rate'})
    return charts.normalize_chart_options({key: st.session_state['bd_chart_saved_' + key]
                                           for key in charts.CHART_DEFAULTS})


def main():
    st.set_page_config(page_title='BD Insight | Bangladesh Market Intelligence Platform',layout='wide',initial_sidebar_state='expanded')
    st.html(CSS)
    st.html(appearance_css(st.session_state.get('bd_appearance', 'Light')))
    if st.session_state.get('bd_page') not in PAGES:
        st.session_state['bd_page'] = PAGES[0]
    with st.sidebar:
        st.html(brand())
        st.caption('RESEARCH WORKSPACE')
        for page in PAGES:
            st.button(page,key='bd_nav_'+page,type='primary' if st.session_state['bd_page']==page else 'secondary',width="stretch",on_click=select_page,args=(page,))
        st.divider()
        st.radio('Appearance', ('Light', 'Dark', 'System'), horizontal=True, key='bd_appearance')
        st.divider()
        st.markdown('**Data provenance**')
        st.caption('Bangladesh retail network · Historical aggregate snapshot')
        st.caption('No individual records or locations')
    st.caption('Research workspace / '+st.session_state['bd_page'])
    try:
        data = load_dashboard_data()
    except DashboardDataError:
        st.error('Verified aggregate data is unavailable. Please contact the maintainer.')
        st.stop()
        return
    try:
        require_candidate(data)
    except DashboardDataError:
        st.error('The aggregate validation contract is invalid.')
        st.stop()
        return
    page=st.session_state['bd_page']
    st.html('<main id="bd-page-top" class="bd-page">'+RENDER[page](data)+'</main>')
    if page in ('Overview', 'Data Quality'):
        source_explorer(data)
    if page == 'Methodology':
        metric_explorer(data)
    if page != 'Methodology':
        options = chart_controls(page)
        render_charts(st, data, page, st.session_state.get('bd_appearance', 'Light'), options=options)
    if st.session_state.pop('bd_scroll_pending', False):
        st.html(
            FOOTER
            + f'<span hidden data-bd-nav="{int(st.session_state["bd_nav_seq"])}"></span>'
            + """
<script>

requestAnimationFrame(() => {
    requestAnimationFrame(() => {
        const target = document.getElementById("bd-page-top");
        for (let node = target; node; node = node.parentElement) {
            if (node.scrollTop !== 0) {
                node.scrollTo({
                    top: 0,
                    behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches
                        ? "instant"
                        : "smooth"
                });
            }
        }
    });
});

</script>
""",
            unsafe_allow_javascript=True,
        )
    else:
        st.html(FOOTER)


if __name__=='__main__':
    main()
