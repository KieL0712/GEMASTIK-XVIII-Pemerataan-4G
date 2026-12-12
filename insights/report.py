"""Count source records and compare geographic and settlement-based gaps."""
from pathlib import Path
import pandas as pd

out = Path(__file__).resolve().parent
d = pd.read_excel(out.parent/'data/banyaknya-desa-yang-menerima-sinyal-internet-telepon-seluler-4g.xlsx',
                  header=None,skiprows=2)
d.columns = ['key','district','regency','province_id','village','district_name',
             'regency_name','province','area','settled','signal','res_signal','good','res_good']
# The final aggregate row lacks identifiers. Keep the first observation, Faithowes.
d = d[d.key.notna()].copy()
assert d.key.is_unique and d.iloc[0].village == 'Faithowes'
d['code'] = d.key.str.split('%').str[0]
for col in ['signal','res_signal','good']:
    assert d[col].between(-0.0001,1.0001).all()
    d[col] = d[col].clip(0,1)
assert (d.area>0).all() and (d.settled>=0).all()
d['gap'] = d.area*(1-d.signal)
d['res_gap'] = d.settled*(1-d.res_signal)
p = d.groupby('province').agg(records=('key','size'), mean_coverage=('signal','mean'),
    total_km2=('area','sum'), gap_km2=('gap','sum'), settlement_km2=('settled','sum'),
    settlement_gap_km2=('res_gap','sum')).sort_values('gap_km2', ascending=False)
p['coverage_pct'] = 100*(1-p.gap_km2/p.total_km2)
p['mean_coverage'] *= 100
assert p.records.sum()==len(d) and len(p)==34
p.round(5).to_csv(out/'results.csv')
d.nlargest(10,'gap')[['village','regency_name','province','gap']].round(3).to_csv(out/'priority.csv',index=False)
print(len(d),d.code.nunique(),d.regency.nunique(),d.signal.mean(),d.good.mean(),
      d.gap.sum(),d.area.sum(),d.res_gap.sum(),d.settled.sum(),(d.signal<.9).mean(),(d.signal<.5).mean())
print(p.nlargest(6,'settlement_gap_km2').to_string())

