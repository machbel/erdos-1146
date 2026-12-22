"""Collects the certificates of this folder into tables and writes data.json for fits.py.  usage: python collect.py"""
import json, glob, os, re, math
HERE = os.path.dirname(os.path.abspath(__file__))
C = os.path.join(HERE, 'certs')
# certified lower bounds of the previous notes (pub1146/notes/lambda_numerics.md, lambda_numerics2.md)
OLD_L = {12: 1.1493, 16: 1.0478, 20: 0.9638, 24: 0.9233, 28: 0.8826, 32: 0.8585, 36: 0.8288, 40: 0.8088, 44: 0.7894,
         48: 0.7403, 56: 0.6765, 64: 0.6314, 80: 0.1516, 96: 0.0745}
OLD_U = {20: 0.9668, 24: 0.9262, 28: 0.8854, 32: 0.8611, 36: 0.8373, 40: 0.8252, 44: 0.8057, 48: 0.7943, 56: 0.7749,
         64: 0.7538, 80: 0.7332, 96: 0.7176}
ver = {}
fnv = os.path.join(HERE, 'verify_ub_log.jsonl')
if os.path.exists(fnv):
    for line in open(fnv):
        r = json.loads(line); ver[r['file']] = r
def ld(name):
    fn = os.path.join(C, name)
    return json.load(open(fn)) if os.path.exists(fn) else None
Ks = sorted({int(re.search(r'_K(\d+)', f).group(1)) for f in glob.glob(os.path.join(C, '*_K*.json'))})
newL = {}
for f in glob.glob(os.path.join(C, 'lb_K*_j1*.json')):
    c = json.load(open(f))
    if c.get('full') and c.get('L'):
        newL[c['K']] = max(newL.get(c['K'], 0), math.floor(c['L'] * 1e6) / 1e6)
data = {}; dstruct = {}
print("| K | U (general search) | conv. ratio | U* (structured family) | U*/U | U three-family | U one-term | L certified | L/U | old U |")
print("|---|---|---|---|---|---|---|---|---|---|")
for K in Ks:
    ub = ld(f'ub_K{K}.json'); st = ld(f'struct_K{K}.json'); th = ld(f'three_K{K}.json'); s1 = ld(f's1_K{K}.json')
    def U(c, name):
        if c is None: return None
        v = ver.get(name)
        return v['U_iv'] if v and abs(v['U_float'] - c['U_float']) < 1e-12 else None
    def fmt(c, name):
        if c is None: return ''
        u = U(c, name)
        return f"{math.ceil(u * 1e6) / 1e6:.6f}" if u else f"({c['U_float']:.6f} unverified)"
    L = max(OLD_L.get(K, 0), newL.get(K, 0)) or None
    if U(ub, f'ub_K{K}.json') and ub['ratio'] >= 0.99:          # the fits use converged searches only
        data[K] = [L, math.ceil(U(ub, f'ub_K{K}.json') * 1e6) / 1e6, 'ub']
    if U(st, f'struct_K{K}.json') and st.get('exact'):
        dstruct[K] = math.ceil(U(st, f'struct_K{K}.json') * 1e6) / 1e6
    rat = f"{ub['ratio']:.4f}" if ub else ''
    uu = (ub or {}).get('U_float'); su = (st or {}).get('U_float')
    print(f"| {K} | {fmt(ub, f'ub_K{K}.json')} | {rat} | {fmt(st, f'struct_K{K}.json')}{'' if not st or st.get('exact') else ' (not converged)'} | {su/uu:.4f} |" if (uu and su) else
          f"| {K} | {fmt(ub, f'ub_K{K}.json')} | {rat} | {fmt(st, f'struct_K{K}.json')}{'' if not st or st.get('exact') else ' (not converged)'} | |", end='')
    print(f" {fmt(th, f'three_K{K}.json')} | {fmt(s1, f's1_K{K}.json')} | {'' if L is None else (format(L, '.6f') if (K in newL and newL[K] >= OLD_L.get(K, 0)) else format(L, '.4f'))}{' (new)' if K in newL and newL[K] >= OLD_L.get(K, 0) else ''} | "
          f"{'' if (L is None or K not in data) else format(math.floor(1e4 * L / data[K][1]) / 1e4, '.4f')} | {OLD_U.get(K, '')} |")
json.dump({str(k): v for k, v in sorted(data.items())}, open(os.path.join(HERE, 'data.json'), 'w'), indent=0)
json.dump({str(k): v for k, v in sorted(dstruct.items())}, open(os.path.join(HERE, 'data_struct.json'), 'w'), indent=0)
print(f"\ndata.json written: {len(data)} values of K; data_struct.json: {len(dstruct)}")
