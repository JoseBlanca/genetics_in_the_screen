import re,sys
from pathlib import Path
S=Path(sys.argv[1])
def L(n): return [l.split('|',4) for l in (S/n).read_text().splitlines()]
def off(s,k): return {int(x)+k for x in s.split()}
T=[('v',r'\bivf\b|i\. ?v\. ?f|in[ -]vitro|test[- ]tube|icsi|vitro'),('i',r'insemin|\biui\b'),('g',r'(sperm|egg)s? (donor|bank|donat)|donated (his |her )?(sperm|egg)|donor'),('e',r'embryo|fro?ee?zen? (her |your )?eggs|frozen'),('s',r'surroga'),('w',r'artificial (womb|uterus)'),('c',r'fertility (clinic|treat|doctor|special|center|drug)|infertility')]
def tech(t):
    t=t.lower(); r=[k for k,p in T if re.search(p,t)]
    return ','.join(r) or 'o'
desc3={1:"D|A couple who cannot conceive work out whether they can afford IVF.",2:"D|A couple are offered IVF at a clinic.",3:"D|A test-tube fertilised embryo is implanted in Emma, a surrogate mother, by a fertility centre.",4:"D|A couple go through IVF and insemination.",5:"S|A woman wants a sperm donor for her frozen egg.",6:"D|A couple facing infertility weigh the cost of IVF and its alternatives.",8:"D|A couple trying for a child consider IVF with its daily hormone injections.",10:"S|A family used IVF with embryo screening to have a child who could be a donor for a sibling; second part of the story.",13:"D|A couple are told they can have a child through IVF; the process is explained in the film.",15:"S|A child conceived by in vitro fertilisation falls ill and the doctors ask whether the procedure was contaminated.",17:"D|A wife relies on an IVF programme in which her husband's sperm is to be put into her egg cells.",19:"D|A couple use an egg donor, and a person is accused of pretending to be the donor.",21:"D|A dead man had fathered many children as a donor of a sperm bank.",23:"S|Janet and her partner had conceived through IVF; the partner's sister goes to court over the last frozen embryo.",24:"D|Several patients who had IVF at the Rothstein clinic fall ill or die.",26:"D|Two couples plan to share a baby and talk of donors, IVF and insemination.",27:"S|A series about surrogacy: people collect signatures against IVF for surrogacy.",36:"D|A couple have an embryo implanted at a clinic.",37:"D|A woman turns out to be the egg donor of the family's child.",42:"S|A mother had her child after years of IVF.",48:"D|A court hears the case of a surrogacy contract in which the surrogate became pregnant through in vitro fertilisation.",52:"S|The farm looks after a herd of cows used for IVF under a contract.",53:"S|A woman was inseminated at a fertility clinic with sperm that carried an altered DNA.",60:"D|A man who gives his sperm to women without charge is taken to court.",61:"D|A couple who cannot have children after six failed IVF attempts talk of surrogacy abroad.",64:"S|One of three linked stories has a couple who go through an embryo transfer and an IVF pregnancy.",66:"D|An actor becomes an egg donor.",71:"S|A couple go for IVF; the clinic does embryo transfers and inseminations.",79:"D|A divorced couple's frozen embryos are in dispute.",80:"D|A couple worn out by IVF turn to another method to have a child.",92:"S|A surrogate is to carry the child of her boss's couple, who are choosing an egg donor.",94:"D|Frozen embryos are held for ransom and the detectives try to get them back.",98:"S|A person looks for a sperm donor for artificial insemination.",102:"D|A case about a fertility practice with unauthorised drugs, embryo transfers and sperm freezing.",105:"M|In a law class a case about the visiting rights of a sperm donor is discussed.",107:"S|A couple who wish to adopt had tried in vitro fertilisation.",110:"D|A case at a fertility clinic where a frozen-embryo or egg-donor choice is at issue.",126:"D|A woman looks for a sperm donor.",136:"D|A person looks for a sperm donor among people they know.",142:"D|A woman has had many IVF injections in an effort to have a child.",158:"D|A couple go through their last round of IVF and the embryo transfer succeeds.",169:"D|A woman enters an IVF programme.",177:"D|A couple have an embryo implanted in a surrogate mother.",179:"D|A couple go through IVF, embryo transfers and a donor of their own."}
rows=[]
def add(r,role,cert,kind,desc): rows.append('|'.join(['tt'+r[0],tech(r[4]),role,cert,kind,desc or '@'+' / '.join(x.strip() for x in r[4].replace('﻿','').split(' / ')[:2])]))
ex3={14,22,85,97}
for n,r in enumerate(L('s3.txt'),1):
    if n in ex3: continue
    role,d='S',''
    if n in desc3: role,d=desc3[n].split('|')
    if n==101: role='M'
    add(r,role,'m',{52:'animal',95:'alien'}.get(n,''),d)
ex2=off('3 7 53 64 89 107 113 129 155 156 181 194 242 243',0)
U2=off('1 2 4 5 16 17 19 22 23 24 26 56 59 60 61 65 73 74 78 84 87 90 92 94 115 124 130 135 138 141 152 160 162 166 168 174 177 185 209 211 212 213 218 219 220 232 236 241 244',0)
D2={102:"A couple whose IVF attempts have failed want to try again.",137:"A woman looks for a sperm donor, not a partner.",9:"The dog Ladybird is entered in an in vitro fertilisation programme.",228:"A case about a fertility clinic, whose founder helped thousands of children to be born, and a sperm donor.",190:"A pregnant character got pregnant through IVF; the family try embryo transfers."}
for n,r in enumerate(L('s2.txt'),1):
    if n in ex2: continue
    role='U' if n in U2 else 'S'
    d=D2.get(n,'') if n!=190 else ''
    if n in(102,137,9,228): role='D'
    add(r,role,'l' if role=='U' else 'm',{1:'alien',9:'animal'}.get(n,''),d)
ex1=off('1 3 4 8 15 21 23 26 36 44 50 55 58 59 62 64 65 69 76 81 104 112 117 124 138 139 141 149 156 159 160 162 169 171 172 207 210 223 231 234 240 247 289 290 301 307 310 319 332 344 347 358 376 391 396 399 403 409 410 411 413 415 419 421 432 437 438 441 445 458 465 468 486 488 501 504 514 525',0)
ex1|=off('8 13 17 53 59 67 94 107 120 123 124 157 188 215 220 225 226 235 263 267 278 284 297 310 314 343 346 355 364 429 442 449 459 463 506 516 520 523',527)
ex1|=off('1 23 31',1049)
al1={7,11,31,33,63,80}
per=re.compile(r"\b(we|we've|we're|i|i'm|i've|i'd|i'll|she|she's|her|he|he's|they|they'd|your|my|our|their|you)\b",re.I)
for n,r in enumerate(L('s1.txt'),1):
    if n in ex1: continue
    if len(r)<5: print(n,r)
    role='U' if per.search(r[4]) else 'M'
    d=''
    if n==5: role,d='S',"In a computer-ruled society children are born from test tubes, without parents."
    add(r,role,'l','alien' if n in al1 else 'animal' if n in(148,179,32) else '',d)
Path('work/decisions/subs.txt').write_text('\n'.join(rows)+'\n')
from collections import Counter
print(len(rows),Counter(x.split('|')[2] for x in rows),Counter(x.split('|')[1] for x in rows).most_common(12))
