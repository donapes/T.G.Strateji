import yfinance as yf
import pandas as pd

t = yf.Ticker("XU100.IS")

# Gunluk veri (3 yil)
d = t.history(period="3y", interval="1d")
d = d.reset_index()
d = d.rename(columns={"Date":"date","Open":"open","High":"high","Low":"low","Close":"close","Volume":"volume"})
d[["date","open","high","low","close","volume"]].to_csv("XU100.csv", index=False)
print("XU100.csv olusturuldu:", len(d), "satir")

# 5 dakikalik veri (son 60 gun)
m = t.history(period="60d", interval="5m")
m = m.reset_index()
m = m.rename(columns={"Datetime":"date","Open":"open","High":"high","Low":"low","Close":"close","Volume":"volume"})
m[["date","open","high","low","close","volume"]].to_csv("XU100_5min.csv", index=False)
print("XU100_5min.csv olusturuldu:", len(m), "satir")

# 1 dakikalik veri (son 7 gun, Yahoo siniri)
m1 = t.history(period="7d", interval="1m")
m1 = m1.reset_index()
m1 = m1.rename(columns={"Datetime":"date","Open":"open","High":"high","Low":"low","Close":"close","Volume":"volume"})
m1[["date","open","high","low","close","volume"]].to_csv("XU100_1min.csv", index=False)
print("XU100_1min.csv olusturuldu:", len(m1), "satir")

# 15 dakikalik veri (son 60 gun)
m15 = t.history(period="60d", interval="15m")
m15 = m15.reset_index()
m15 = m15.rename(columns={"Datetime":"date","Open":"open","High":"high","Low":"low","Close":"close","Volume":"volume"})
m15[["date","open","high","low","close","volume"]].to_csv("XU100_15min.csv", index=False)
print("XU100_15min.csv olusturuldu:", len(m15), "satir")