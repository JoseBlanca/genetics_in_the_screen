import sys, json
sys.path.insert(0, '.')
import derive_common as C, derive_A, derive_B
coder, wid = sys.argv[1], sys.argv[2]
mod = derive_A if coder.startswith('A') else derive_B
facts, conf = C.work_inputs(wid)
d = C.load_json(f'round1/{coder}/{wid}.judgements.json')
der, rep = mod.derive(d, wid, facts, conf)
der.pop('contributions', None)
print(json.dumps(der, indent=1, ensure_ascii=False)[:6000])
