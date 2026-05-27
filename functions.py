import re, math
from collections import Counter

# convert_unit & fmt_result dihapus (Unit Converter tidak dipakai)

def parse_data(txt):
    tokens = re.split(r'[\s,;]+', txt.strip())
    out = []
    for t in tokens:
        try:    out.append(float(t))
        except: pass
    return out

def fmt(n):
    if isinstance(n, str): return n
    try:
        ni = int(n)
        if n == ni and abs(ni) < 1_000_000_000: return f"{ni:,}"
    except: pass
    return f"{n:,.4f}".rstrip('0').rstrip('.')

def statistik(data):
    n   = len(data); s = sorted(data)
    mn, mx = s[0], s[-1]
    avg = sum(data)/n
    mid = n//2
    med = (s[mid-1]+s[mid])/2 if n%2==0 else s[mid]
    freq = Counter(data); mf = max(freq.values())
    modes = sorted(k for k,v in freq.items() if v==mf)
    mod_str = "Tidak ada" if len(modes)==n else ", ".join(fmt(m) for m in modes)
    var = sum((x-avg)**2 for x in data)/n
    std = math.sqrt(var)
    return {
        "Mean":fmt(avg),"Median":fmt(med),"Modus":mod_str,
        "Nilai Minimum":fmt(mn),"Nilai Maksimum":fmt(mx),
        "Range":fmt(mx-mn),"Varians":fmt(var),
        "Standar Deviasi":fmt(std),"Jumlah Data":str(n),"Total":fmt(sum(data)),
    }
