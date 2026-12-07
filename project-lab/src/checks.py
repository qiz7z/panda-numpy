"""学习项目的验收函数。只读原始数据，不替学生完成 Notebook。"""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def check_chipotle(clean):
    raw = pd.read_csv(ROOT / 'data/raw/chipotle.tsv', sep='\t')
    assert isinstance(clean, pd.DataFrame), 'clean 应当是 DataFrame'
    assert len(clean) == len(raw), '本练习保留全部明细，不能凭外观直接去重'
    expected = pd.to_numeric(raw['item_price'].str.strip().str.replace('$', '', regex=False))
    cents = (expected * 100).round().astype('int64')
    pd.testing.assert_series_equal(clean['line_cents'].reset_index(drop=True), cents, check_names=False)
    assert pd.api.types.is_integer_dtype(clean['line_cents']), '金额用整数美分保存'
    assert clean['quantity'].gt(0).all()
    assert np.allclose(clean['unit_usd'], cents / 100 / raw['quantity'])
    print('通过：金额语义、精度、行数和单价检查')


def check_orders(orders, clean):
    expected = clean.groupby('order_id').agg(
        amount_cents=('line_cents', 'sum'), units=('quantity', 'sum'), lines=('quantity', 'size')
    )
    pd.testing.assert_frame_equal(orders.sort_index(), expected.sort_index(), check_dtype=False)
    assert orders['amount_cents'].sum() == clean['line_cents'].sum()
    print('通过：订单汇总逐项正确，明细与汇总金额对账一致')


def check_products(products, clean):
    expected = clean.groupby('item_name').agg(
        units=('quantity', 'sum'), amount_cents=('line_cents', 'sum')
    )
    pd.testing.assert_frame_equal(products.sort_index(), expected.sort_index(), check_dtype=False)
    print('通过：商品销量与金额汇总正确')


def check_tag_features(features, source):
    required = ['old_count', 'new_count', 'added_count', 'removed_count', 'common_count', 'jaccard']
    assert len(features) == len(source)
    assert features['t_id'].astype(str).tolist() == source['t_id'].astype(str).tolist()
    for name in required:
        assert name in features, f'缺少字段 {name}'
    def parse(value):
        if pd.isna(value):
            return None
        return {x.strip() for x in str(value).split('；') if x.strip()}
    for position, (_, row) in enumerate(source.iterrows()):
        old, new = parse(row['tags']), parse(row['new_tags_exp18'])
        actual = features.iloc[position]
        if old is None or new is None:
            assert actual[required].isna().all(), '原始标签缺失的比较应标为未知，不能当作全部删除'
            continue
        expected = [len(old), len(new), len(new-old), len(old-new), len(old&new)]
        assert list(actual[required[:5]]) == expected, f'第 {position} 行集合比较不正确'
        if old | new:
            assert np.isclose(float(actual['jaccard']), len(old&new)/len(old|new))
        else:
            assert pd.isna(actual['jaccard']), '两边均为空时本项目定义相似度为未知'
    print('通过：集合比较正确，缺失标签没有误计为删除')


def check_tag_long(long, source):
    expected = []
    for row in source.itertuples():
        if pd.isna(row.new_tags_exp18):
            continue
        for tag in sorted({x.strip() for x in row.new_tags_exp18.split('；') if x.strip()}):
            expected.append((str(row.t_id), tag))
    actual = [(str(a), str(b)) for a, b in long[['t_id', 'tag']].itertuples(index=False, name=None)]
    assert sorted(actual) == sorted(expected), '长表应每位教师每个新标签一行，去重且排除缺失/空白'
    print('通过：标签长表与原始标签逐项一致')


def check_bikes(bikes):
    raw = pd.read_csv(ROOT/'data/raw/bikes.csv', sep=';', encoding='latin1')
    dates = pd.to_datetime(raw['Date'], format='%d/%m/%Y')
    expected = pd.Series(raw['Berri 1'].to_numpy(), index=pd.DatetimeIndex(dates, name='date'), name='rides')
    pd.testing.assert_series_equal(bikes['rides'], expected, check_dtype=False)
    assert bikes.index.is_unique and bikes.index.is_monotonic_increasing
    print('通过：日期格式、索引、计数列正确')


def check_weather(weather_daily):
    raw = pd.read_csv(ROOT/'data/raw/weather_2012.csv')
    raw.index = pd.to_datetime(raw['Date/Time'], format='%Y-%m-%d %H:%M:%S')
    expected = raw.resample('D').agg(temp_c=('Temp (C)', 'mean'), hours=('Temp (C)', 'count'))
    expected.index.name = 'date'
    pd.testing.assert_frame_equal(weather_daily, expected, check_freq=False, check_dtype=False)
    print('通过：逐小时天气已正确聚合到逐日，保留了有效小时数')


def check_join(daily, bikes, weather_daily):
    assert daily.index.equals(bikes.index), '左连接必须保留自行车观测日期'
    assert len(daily) == len(bikes), '不要将日计数直接连接逐小时天气'
    pd.testing.assert_series_equal(daily['rides'], bikes['rides'])
    expected = weather_daily['temp_c'].reindex(bikes.index)
    pd.testing.assert_series_equal(daily['temp_c'], expected, check_dtype=False, check_freq=False)
    assert daily['temp_c'].notna().all(), '当前快照的所有自行车日期均应匹配到天气'
    print('通过：连接没有膨胀，逐日计数完整保留')
