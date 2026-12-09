from lib import *
import json, datetime
NAMES={'AAPL':'苹果','AMZN':'亚马逊','META':'Meta','MSFT':'微软','QQQ':'纳指100 ETF','GOOGL':'谷歌 Alphabet','AVGO':'博通','XLK':'科技板块 ETF','NVDA':'英伟达','TSM':'台积电','SMH':'半导体 ETF'}
META={
'AAPL':dict(score=6,reason='唯一趋势完好的：站在 50 日和 200 日均线上方，但贴近 343.7–360.8 区间上沿。',
  sup='343.7（12/3 低点）/ 340.6（11/20 低点）',res='359.5（11/27 高点）/ 360.8（11/13 高点，52 周高）',
  event='下次财报：预计美东 2027-01-28 盘后（第三方预计，公司未确认）'),
'AMZN':dict(score=5,reason='略高于两条均线，在区间里来回震荡，缩量。',
  sup='236.0（11/25 低点）',res='267.0（12/2 高点）/ 274.0–275.3（11/9、11/19 高点）',
  event='下次财报：预计美东 2027-02-04 盘后（第三方预计）'),
'META':dict(score=5,reason='下跌后的修复，50 日线仍向下。',
  sup='627.2（200 日均线）/ 623.6（20 日均线）/ 558.7（11/20 低点）',res='669.3（12/8 日内高点）',
  event='下次财报：预计美东 2027-01-27 盘后（第三方预计）'),
'MSFT':dict(score=4,reason='在 50 日线下方，当天 +4% 上涨只是反弹。',
  sup='446.1（12/4 低点）',res='494.0（20 日均线）/ 514.9（50 日均线）',
  event='下次财报：预计美东 2027-01-27 盘后（第三方预计）；分红支付日美东 12/10'),
'QQQ':dict(score=4,reason='在两条均线下方，缩量。',
  sup='606.2（11/20 低点）',res='657.7（20 日均线）/ 675.5（12/3 高点）/ 685.7（200 日均线）',
  event='ETF，无财报；宏观：FOMC 美东 12/9 14:00、CPI 美东 12/10 08:30'),
'GOOGL':dict(score=3,reason='在两条均线下方，两条均线都向下。',
  sup='262.7（11/25 低点，52 周低）',res='301.7（12/1 高点）/ 309.1（50 日均线）',
  event='下次财报：预计美东 2027-02-03 盘后（第三方预计）'),
'AVGO':dict(score=3,reason='在两条均线下方；美东 12/9 盘后发财报，财报前不开仓。',
  sup='278.0（11/25 低点）',res='329.3（20 日均线）/ 335.8（50 日均线）/ 346.1（12/1 高点）',
  event='财报：美东 2026-12-09 盘后（Broadcom 官方确认），电话会 17:00 ET'),
'XLK':dict(score=3,reason='在两条均线下方，缩量。',
  sup='148.1（11/20 低点）',res='163.0（20 日均线）/ 168.4（12/3 高点）/ 172.4（200 日均线）',
  event='ETF，无财报；受 AVGO 12/9 盘后财报、FOMC/CPI 影响'),
'NVDA':dict(score=2,reason='下跌趋势，接近 52 周低点 124.5；远低于 50/200 日均线。',
  sup='124.5（11/20 低点，52 周低）',res='151.9（20 日均线）/ 160.0（12/1 高点）',
  event='10-Q 提交截止美东 12/9；下次财报：预计 2027-02-24（第三方预计）'),
'TSM':dict(score=2,reason='下跌趋势，远低于 50/200 日均线；11 月营收美东 12/10 公布。',
  sup='318.5（11/20 低点）',res='365.8（20 日均线）/ 381.9（12/3 高点）/ 403–405（200/50 日均线）',
  event='11 月营收：台北 2026-12-10 13:30（= 美东 12/10 00:30，北京 12/10 13:30）'),
'SMH':dict(score=2,reason='半导体板块破位下行，远低于 50/200 日均线，缩量。',
  sup='393.9（11/25 低点）',res='454.3（20 日均线）/ 473.9（12/3 高点）',
  event='ETF，无财报；受 AVGO 财报 12/9 盘后、TSM 月营收 12/10 影响'),
}
out=[]
for t in T:
    df,_=load(t); df=add(df); r=df.iloc[-1]; p=df.iloc[-2]
    d=df.tail(140)
    def f(x,n=2): return None if pd.isna(x) else round(float(x),n)
    bars=[dict(d=str(i),o=f(a.o),h=f(a.h),l=f(a.l),c=f(a.c),v=int(a.v),m20=f(a.ma20),m50=f(a.ma50),m200=f(a.ma200)) for i,a in d.iterrows()]
    y=df.tail(252)
    m=dict(META[t])
    m.update(dict(t=t,name=NAMES[t],o=f(r.o),h=f(r.h),l=f(r.l),c=f(r.c),prev=f(p.c),chg=f((r.c/p.c-1)*100),chgabs=f(r.c-p.c),
      ma20=f(r.ma20),ma50=f(r.ma50),ma200=f(r.ma200),vs20=f((r.c/r.ma20-1)*100),vs50=f((r.c/r.ma50-1)*100),vs200=f((r.c/r.ma200-1)*100),
      sl50=f((r.ma50/df.ma50.iloc[-11]-1)*100),sl200=f((r.ma200/df.ma200.iloc[-21]-1)*100),
      rsi=f(r.rsi,1),vr=f(r.vr),atr=f(r.atr),hi52=f(y.h.max()),lo52=f(y.l.min()),vol=int(r.v),bars=bars))
    out.append(m)
json.dump(out,open('data.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(json.dumps(out)))
