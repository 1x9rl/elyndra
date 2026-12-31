#!/usr/bin/env python3
"""Builds assets/body_f.bin and body_m.bin from the MakeHuman base mesh, targets and rig
(assets released CC0, https://github.com/makehumancommunity/makehuman).
usage: mhbody.py <makehuman/data folder> <assets folder>"""
import sys, json, struct, numpy as np
D, OUT = sys.argv[1], sys.argv[2]
V, F, grp = [], [], None
for l in open(D+'/3dobjs/base.obj'):
    s = l.split()
    if not s: continue
    if s[0] == 'v': V.append([float(x) for x in s[1:4]])
    elif s[0] == 'g': grp = s[1]
    elif s[0] == 'f' and grp == 'body': F.append([int(x.split('/')[0])-1 for x in s[1:]])
V = np.array(V)
SK = json.load(open(D+'/rigs/default.mhskel'))
WT = json.load(open(D+'/rigs/default_weights.mhw'))['weights']

def target(v, name, w):
    for l in open(D+'/targets/macrodetails/'+name+'.target'):
        s = l.split()
        if len(s) == 4 and s[0][0] != '#': v[int(s[0])] += w*np.array([float(x) for x in s[1:]])

def bip(n):
    side = 'L_' if n.endswith('.L') else 'R_' if n.endswith('.R') else ''
    b = n.split('.')[0]
    if b in ('root', 'pelvis', 'spine05'): return 'Pelvis'
    if b == 'spine04': return 'Spine'
    if b in ('spine03', 'spine02'): return 'Spine1'
    if b in ('spine01', 'breast'): return 'Spine2'
    if b.startswith('neck'): return 'Neck'
    for pre, to in (('clavicle', 'Clavicle'), ('shoulder', 'Clavicle'), ('upperarm', 'UpperArm'), ('lowerarm', 'Forearm'),
                    ('wrist', 'Hand'), ('metacarpal', 'Hand'), ('finger', 'Hand'), ('upperleg', 'Thigh'), ('lowerleg', 'Calf'),
                    ('foot', 'Foot'), ('toe', 'Toe0')):
        if b.startswith(pre): return side+to
    return 'Head'

BONES = ['Pelvis', 'Spine', 'Spine1', 'Spine2', 'Neck', 'Head'] + [s+b for s in ('L_', 'R_') for b in
         ('Clavicle', 'UpperArm', 'Forearm', 'Hand', 'Thigh', 'Calf', 'Foot', 'Toe0')]
W = np.zeros((len(V), len(BONES)))
for n, lst in WT.items():
    j = BONES.index(bip(n))
    for i, w in lst: W[i, j] += w
W /= np.maximum(W.sum(1, keepdims=True), 1e-9)

def build(female):
    v = V.copy(); g = 'female' if female else 'male'
    target(v, 'caucasian-%s-young' % g, 1.0)
    mus = .3 if female else 1.25                     # how athletic; chest and hips stay the model's natural average
    target(v, 'universal-%s-young-averagemuscle-averageweight' % g, 1-mus)
    target(v, 'universal-%s-young-maxmuscle-averageweight' % g, mus)
    joint = lambda bone, end='head': v[SK['joints'][SK['bones'][bone][end]]].mean(0)
    J = {}
    for q, S in (('L_', '.L'), ('R_', '.R')):
        J[q+'UpperArm'] = joint('upperarm01'+S); J[q+'Forearm'] = joint('lowerarm01'+S); J[q+'Hand'] = joint('wrist'+S)
        J[q+'Thigh'] = joint('upperleg01'+S); J[q+'Calf'] = joint('lowerleg01'+S); J[q+'Foot'] = joint('foot'+S)
        J[q+'Toe0'] = joint('toe3-1'+S)
    J['Neck'] = joint('neck01'); J['Head'] = joint('head')

    body = np.unique(np.concatenate([np.array(f) for f in F]))
    nb = {int(i): set() for i in body}
    for f in F:
        for a, b in zip(f, f[1:]+f[:1]): nb[a].add(b); nb[b].add(a)
    def relax(sel, times):                          # flattens fine detail that must not show through swimwear
        for _ in range(times):
            new = {i: v[i]*.35 + v[list(nb[i])].mean(0)*.65 for i in sel}
            for i, p in new.items(): v[i] = p
    hip = (J['L_Thigh']+J['R_Thigh'])/2
    H = J['Neck'][1]-hip[1]
    if female:                                  # under a swimsuit the chest is one smooth cup: refit its tip from the skin around it
        for s in (1, -1):
            c = [i for i in body if s*v[i, 0] > .3 and hip[1]+.5*H < v[i, 1] < hip[1]+.85*H]
            tip = v[max(c, key=lambda i: v[i, 2])].copy()
            quad = lambda p: np.stack([np.ones(len(p)), p[:, 0], p[:, 1], p[:, 0]**2, p[:, 1]**2, p[:, 0]*p[:, 1]], 1)
            near = np.array([i for i in body if v[i, 2] > tip[2]-.75])
            d = np.linalg.norm(v[near, :2]-tip[:2], axis=1)
            ring, core = near[(d >= .34) & (d < .62)], near[d < .34]
            coef = np.linalg.lstsq(quad(v[ring]-tip), v[ring, 2], rcond=None)[0]
            v[core, 2] = quad(v[core]-tip) @ coef
            relax([int(i) for i in near[d < .46]], 6)
    relax([int(i) for i in body if abs(v[i, 0]) < .55 and hip[1]-1.1 < v[i, 1] < hip[1]+.15 and v[i, 2] > hip[2]+.3], 14)

    drop = np.zeros(len(V), bool)
    neck_cut = J['Neck'][1]+(J['Head'][1]-J['Neck'][1])*(.72 if female else .8)
    hw = lambda i, n: W[i, BONES.index(n)]
    for i in body:
        if v[i, 1] > neck_cut or hw(i, 'Head') > .8: drop[i] = True
        for q in ('L_', 'R_'):
            e, h = J[q+'Forearm'], J[q+'Hand']; a = h-e; t = np.dot(v[i]-e, a)/np.dot(a, a)
            if hw(i, q+'Hand') > .35 and t > 1.17: drop[i] = True
    faces = [f for f in F if not any(drop[i] for i in f)]
    used = sorted({i for f in faces for i in f}); remap = {i: k for k, i in enumerate(used)}
    tri = []
    for f in faces:
        for k in range(1, len(f)-1): tri += [remap[f[0]], remap[f[k]], remap[f[k+1]]]
    P = v[used].astype('<f4'); Wu = W[used]
    SI = np.argsort(-Wu, 1)[:, :4]; SW = np.take_along_axis(Wu, SI, 1); SW /= SW.sum(1, keepdims=True)
    head = json.dumps({'nv': len(used), 'ni': len(tri), 'bones': BONES,
                       'joints': {k: [round(float(x), 4) for x in p] for k, p in J.items()}}).encode()
    head += b' '*(-len(head) % 4)
    with open('%s/body_%s.bin' % (OUT, 'f' if female else 'm'), 'wb') as o:
        o.write(struct.pack('<I', len(head))+head+P.tobytes()+SI.astype('u1').tobytes()+
                np.round(SW*255).astype('u1').tobytes()+np.array(tri, '<u2').tobytes())
    print(g, len(used), 'verts', len(tri)//3, 'triangles')

build(True); build(False)
