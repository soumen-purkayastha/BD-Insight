"""Aggregate-only Plotly figures for the approved aggregate candidate."""
import plotly.graph_objects as go
from scripts.public_data import require_candidate

PALETTES = {
    'Light': ('#243832', '#176B58', '#9B742E', '#516F82', '#D2DBD3'),
    'Dark': ('#F1EEE5', '#91B8A3', '#D7B579', '#9ABDCF', '#536A60'),
    'System': ('#243832', '#398C73', '#B58A43', '#668DA4', '#81958A'),
}
TABLES = [('stg_shop', 'Shop records'), ('stg_target', 'Target records'), ('stg_product', 'Catalogue records')]
COVERAGE = [('shop_match_rate', 'Shop-code matching'), ('target_match_rate', 'Target record linkage'),
            ('coordinate_pair_complete_rate', 'In-range coordinate pairs'), ('target_data_complete_rate', 'Target data completeness')]
CATALOGUE = [('catalogue_sku_count', 'SKU identifiers'), ('catalogue_product_count', 'Product identifiers'),
             ('catalogue_type_count', 'Type labels'), ('catalogue_brand_count', 'Brand labels')]
FIELDS = tuple(f'prod_{i}' for i in range(1, 18)) + ('Total',)
# System mode follows the dashboard's CSS media query for chart tick/legend text.
CHART_CSS = '''<style>
[data-testid="stPlotlyChart"] .xaxislayer-above text,
[data-testid="stPlotlyChart"] .yaxislayer-above text,
[data-testid="stPlotlyChart"] .legendtext,
[data-testid="stPlotlyChart"] .annotation-text,
[data-testid="stPlotlyChart"] .xtitle,
[data-testid="stPlotlyChart"] .ytitle,
[data-testid="stPlotlyChart"] .bartext {fill:var(--bd-fg)!important}
</style>'''


def _layout(fig, mode, height):
    fg, accent, gold, blue, grid = PALETTES.get(mode, PALETTES['Light'])
    fig.update_layout(template='none', paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                      font=dict(color=fg, size=13, family='Arial, sans-serif'),
                      height=height, autosize=True, margin=dict(l=10,r=20,t=18,b=45),
                      showlegend=False, hoverlabel=dict(bgcolor='#183B32',font_color='#FFFFFF'),
                      xaxis=dict(fixedrange=True,gridcolor=grid,zeroline=False,automargin=True),
                      yaxis=dict(fixedrange=True,showgrid=False,automargin=True))
    return fig


def _bars(labels, values, mode, height=300, *, percent=False, counts=None, color_index=1):
    p = PALETTES.get(mode, PALETTES['Light'])
    fmt = (lambda v: 'N/A' if v is None else f'{v:.2f}%') if percent else (lambda v: f'{v:,}')
    hover = '%{y}<br>%{text}<extra></extra>'
    if counts is not None:
        hover = '%{y}<br>%{text}<br>%{customdata[0]:,} / %{customdata[1]:,}<extra></extra>'
    fig = go.Figure(go.Bar(x=values,y=labels,orientation='h',marker_color=p[color_index],
                           text=[fmt(v) for v in values],textposition='outside',cliponaxis=False,
                           customdata=counts,hovertemplate=hover))
    _layout(fig,mode,height)
    fig.update_yaxes(autorange='reversed',categoryorder='array',categoryarray=labels)
    if percent:
        fig.update_xaxes(range=[0,100],tickvals=[0,25,50,75,100],ticksuffix='%')
        fig.update_layout(margin=dict(r=75))
    else:
        fig.update_xaxes(range=[0,max(max(values,default=0)*1.23,1)],tickformat=',.0f')
    return fig


def _rates(metrics, items, mode, height):
    values = [metrics[k]['value'] for k,_ in items]
    counts = [[metrics[k]['numerator'],metrics[k]['denominator']] for k,_ in items]
    return _bars([label for _,label in items],values,mode,height,percent=True,counts=counts)


def _partition(labels, values, mode):
    p = PALETTES.get(mode, PALETTES['Light'])
    total = sum(values)
    fig = go.Figure(go.Pie(labels=labels, values=values, hole=.68,sort=False,
                          marker=dict(colors=[p[1],p[2],p[3]][:len(values)]),textinfo='none',
                          hovertemplate='%{label}<br>%{value:,} records<br>%{percent:.2%}<extra></extra>'))
    _layout(fig,mode,310)
    fig.add_annotation(x=.5,y=.5,text=f'{total:,}<br>records',showarrow=False,font=dict(size=15))
    return fig


def _default_chart_specs(data, page, mode, *, skip_figure=None, sort="default"):
    """Return chart key, heading, figure, and accessible aggregate text. No raw records."""
    require_candidate(data)
    m, inv, r = data['metrics'],data['inventory'],data['relationship']
    if page == 'Overview':
        labels = [label for _,label in TABLES]
        rows = [inv[k]['rows'] for k,_ in TABLES]
        yield ('source_mix','Source composition',(None if skip_figure and skip_figure('source_mix') else _bars(labels,rows,mode,color_index=1)),
               ' | '.join(f'{label}: {n:,}' for label,n in zip(labels,rows)) + '. Mixed table grains; not distinct real-world entities.')
        coverage = _ordered_metric_items(m, COVERAGE, sort)
        yield ('evidence_coverage','Evidence coverage',_rates(m,coverage,mode,340),
               ' | '.join(f'{label}: {m[k]["numerator"]:,}/{m[k]["denominator"]:,}' for k,label in coverage) + '. Each rate uses its own denominator.')
    elif page == 'Retail Network & Catalogue':
        catalogue = _ordered_metric_items(m, CATALOGUE, sort)
        labels = [label for _,label in catalogue]
        values = [m[k]['value'] for k,_ in catalogue]
        yield ('catalogue','Independent catalogue profile',_bars(labels,values,mode,340,color_index=3),
               ' | '.join(f'{label}: {n:,}' for label,n in zip(labels,values)) + '. No verified mapping to target fields.')
        complete = m['target_data_complete_rate']['numerator']
        blank = m['matched_target_all_blank_count']['value']
        remainder = r['matched_rows'] - complete - blank
        labels = ['All 18 finite','All 18 blank']
        values = [complete,blank]
        if remainder:
            labels.append('Other matched rows'); values.append(remainder)
        yield ('target_partition','Matched target-data composition',(None if skip_figure and skip_figure('target_partition') else _partition(labels,values,mode)),
               ' | '.join(f'{label}: {n:,}' for label,n in zip(labels,values)) + '. Numeric presence, not target achievement.')
    elif page == 'Data Quality':
        labels = [label for _,label in TABLES]
        blanks = [inv[k]['blank_cells'] for k,_ in TABLES]
        yield ('source_blanks','Blank cells by source table',(None if skip_figure and skip_figure('source_blanks') else _bars(labels,blanks,mode,color_index=2)),
               ' | '.join(f'{label}: {n:,}' for label,n in zip(labels,blanks)) + '. Counts, not missingness rates.')
        shop = inv['stg_shop']; diag = shop['diagnostics']
        labels = ['Finite, globally in range','Both blank']; values = [diag['coordinate_pairs_in_range'],diag['coordinate_pairs_both_blank']]
        remainder = shop['rows'] - sum(values)
        if remainder:
            labels.append('Other coordinate status'); values.append(remainder)
        yield ('coordinates','Coordinate-pair evidence',(None if skip_figure and skip_figure('coordinates') else _partition(labels,values,mode)),
               ' | '.join(f'{label}: {n:,}' for label,n in zip(labels,values)) + '. No verified geographic location or positional accuracy.')
        fields = [('target_field_complete_'+f,f) for f in FIELDS]
        yield ('field_completeness','Finite matched target fields',(None if skip_figure and skip_figure('field_completeness') else _rates(m,fields,mode,640)),
               ' | '.join(f'{label}: {m[k]["numerator"]:,}/{m[k]["denominator"]:,}' for k,label in fields) + '. Field names are source labels, not mapped products.')


# Optional chart controls. The original three-argument view remains the default.
CHART_DEFAULTS = {
    'source': 'all', 'source_view': 'count', 'partition_view': 'count',
    'field_view': 'rate', 'fields': FIELDS[:-1], 'include_total': True,
    'sort': 'default',
}
SORT_OPTIONS = ('default', 'label', 'highest', 'lowest')


def normalize_chart_options(options=None):
    options = {} if options is None else options
    result = dict(CHART_DEFAULTS)
    for key, allowed in (
        ('source', ('all',) + tuple(k for k, _ in TABLES)),
        ('source_view', ('count', 'share')),
        ('partition_view', ('count', 'rate')),
        ('field_view', ('count', 'rate')),
        ('sort', SORT_OPTIONS),
    ):
        if options.get(key) in allowed:
            result[key] = options[key]
    fields = options.get('fields', FIELDS[:-1])
    if isinstance(fields, (list, tuple)):
        result['fields'] = tuple(f for f in FIELDS[:-1] if f in fields)
    if type(options.get('include_total')) is bool:
        result['include_total'] = options['include_total']
    return result


def _ordered(rows, sort):
    """Rows are (label, displayed value, numerator, denominator); stable ties."""
    if sort == 'label':
        return sorted(rows, key=lambda row: row[0].casefold())
    if sort in ('highest', 'lowest'):
        sign = -1 if sort == 'highest' else 1
        return sorted(rows, key=lambda row: (row[1] is None, 0 if row[1] is None else sign * row[1]))
    return list(rows)


def _ordered_metric_items(metrics, items, sort):
    """Order label/value pairs without separating their metric identifiers."""
    rows = [(label, metrics[key]['value'], key, None) for key, label in items]
    return [(key, label) for label, _, key, _ in _ordered(rows, sort)]


def _ratio(n, d):
    return n * 100 / d if d is not None and d > 0 else None


def _controlled_bars(rows, mode, *, percent=False, color_index=1, height=300, total_color=False):
    labels = [r[0] for r in rows]
    values = [r[1] for r in rows]
    # An unavailable rate is never drawn as a zero. The caption retains exact counts.
    counts = [[r[2], r[3]] for r in rows] if all(r[3] is not None for r in rows) else None
    fig = _bars(labels, values, mode, height, percent=percent, counts=counts, color_index=color_index)
    if total_color:
        p = PALETTES.get(mode, PALETTES['Light'])
        fig.update_traces(marker_color=[p[2] if label == 'Total' else p[1] for label in labels])
    return fig


def _details(rows, percent=False):
    parts = []
    for label, value, n, d in rows:
        shown = 'Unavailable' if value is None else (f'{value:.2f}%' if percent else f'{value:,}')
        counts = '' if d is None else f' ({n:,} / {d:,})'
        parts.append(f'{label}: {shown}{counts}')
    return ' | '.join(parts)


def _controlled_source(data, key, mode, opt):
    inv = data['inventory']
    share = key == 'source_mix' and opt['source_view'] == 'share'
    count_key = 'rows' if key == 'source_mix' else 'blank_cells'
    total = sum(inv[k][count_key] for k, _ in TABLES)
    rows = []
    for k, label in TABLES:
        if opt['source'] not in ('all', k):
            continue
        n = inv[k][count_key]
        rows.append((label, _ratio(n, total) if share else n, n, total if share else None))
    rows = _ordered(rows, opt['sort'])
    if key == 'source_mix':
        title = 'Source composition (share of all source records)' if share else 'Source composition'
        scope = f'All-source {"denominator" if share else "total"}: {total:,} records. Mixed table grains; not market share or distinct entities.'
    else:
        title = 'Blank cells by source table'
        scope = 'Blank original cells, not affected rows or missingness rates.'
    detail = _details(rows, share) + '. ' + scope
    if share and total == 0:
        return key, title, None, detail + ' Rate unavailable: zero denominator.'
    return key, title, _controlled_bars(rows, mode, percent=share, color_index=1 if key == 'source_mix' else 2), detail


def _controlled_partition(data, key, title, mode, opt):
    m, inv, r = data['metrics'], data['inventory'], data['relationship']
    if key == 'target_partition':
        total = r['matched_rows']
        labels = ['All 18 finite', 'All 18 blank']
        values = [m['target_data_complete_rate']['numerator'], m['matched_target_all_blank_count']['value']]
        other = 'Other matched rows'
        scope = 'Denominator: matched records. Numeric presence, not target achievement.'
    else:
        shop = inv['stg_shop']
        total = shop['rows']
        labels = ['Finite, globally in range', 'Both blank']
        values = [shop['diagnostics']['coordinate_pairs_in_range'], shop['diagnostics']['coordinate_pairs_both_blank']]
        other = 'Other coordinate status'
        scope = 'Denominator: all shop records. No verified geographic location or positional accuracy.'
    remainder = total - sum(values)
    if remainder:
        labels.append(other)
        values.append(remainder)
    percent = opt['partition_view'] == 'rate'
    rows = _ordered([(label, _ratio(n, total) if percent else n, n, total) for label, n in zip(labels, values)], opt['sort'])
    detail = _details(rows, percent) + '. ' + scope + f' Total: {total:,}.'
    if total == 0:
        return key, title + (' (rate)' if percent else ''), None, detail + (' Rate unavailable: zero denominator.' if percent else ' No records in this partition.')
    fig = _controlled_bars(rows, mode, percent=percent) if percent else _partition([r[0] for r in rows], [r[1] for r in rows], mode)
    return key, title + (' (rate)' if percent else ''), fig, detail


def _controlled_fields(data, mode, opt):
    m = data['metrics']
    percent = opt['field_view'] == 'rate'
    def row(f):
        item = m['target_field_complete_' + f]
        return (f, item['value'] if percent else item['numerator'], item['numerator'], item['denominator'])
    rows = _ordered([row(f) for f in opt['fields']], opt['sort'])
    # Total is independently selectable and always separate from component sorting.
    if opt['include_total']:
        rows.append(row('Total'))
    title = 'Finite matched target fields' + (' (count)' if not percent else '')
    scope = 'Field names are source labels, not mapped products. Total is independent; not an established sum. Counts are finite matched records, not target amounts.'
    if not rows:
        return 'field_completeness', title, None, 'No fields selected. Select a component field or enable Total.'
    detail = _details(rows, percent) + '. ' + scope
    if percent and all(r[1] is None for r in rows):
        return 'field_completeness', title, None, detail + ' Rate unavailable: zero denominator.'
    return 'field_completeness', title, _controlled_bars(rows, mode, percent=percent, height=max(300, 100+30*len(rows)), total_color=True), detail


def chart_specs(data, page, mode, *, options=None):
    """Build only the figures required by the selected aggregate views."""
    opt = normalize_chart_options(options)

    def needs_controlled(key):
        if key in ('source_mix', 'source_blanks'):
            return (
                opt['source'] != 'all'
                or opt['sort'] != 'default'
                or (key == 'source_mix' and opt['source_view'] != 'count')
            )
        if key in ('target_partition', 'coordinates'):
            return (
                opt['partition_view'] != 'count'
                or opt['sort'] != 'default'
                or (data['relationship']['matched_rows'] if key == 'target_partition'
                    else data['inventory']['stg_shop']['rows']) == 0
            )
        if key == 'field_completeness':
            return (
                opt['fields'] != FIELDS[:-1]
                or not opt['include_total']
                or opt['field_view'] != 'rate'
                or opt['sort'] != 'default'
                or all(data['metrics']['target_field_complete_'+f]['value'] is None
                       for f in FIELDS)
            )
        return False

    for spec in _default_chart_specs(
        data, page, mode, skip_figure=needs_controlled, sort=opt['sort']
    ):
        key, title, fig, detail = spec
        if fig is not None:
            yield spec
        elif key in ('source_mix', 'source_blanks'):
            yield _controlled_source(data, key, mode, opt)
        elif key in ('target_partition', 'coordinates'):
            yield _controlled_partition(data, key, title, mode, opt)
        elif key == 'field_completeness':
            yield _controlled_fields(data, mode, opt)
        else:
            yield spec


def render_charts(st, data, page, mode, *, options=None):
    specs = list(chart_specs(data,page,mode,options=options))
    if not specs:
        return
    st.html(CHART_CSS)
    st.markdown('### Interactive evidence')
    st.caption('Hover over a chart for exact counts. Historical, locally verified aggregates only.')
    for key, title, fig, detail in specs:
        with st.container(border=True):
            st.markdown('**'+title+'**')
            if fig is None:
                st.info(detail)
                continue
            st.plotly_chart(fig,theme=None,width="stretch",key='bd_chart_'+key,
                            config={'displayModeBar':False,'scrollZoom':False,'responsive':True})
            if key == 'field_completeness':
                st.caption('Field names are source labels, not mapped products.')
                with st.expander('Exact values and interpretation'):
                    st.write(detail)
            else:
                st.caption(detail)
