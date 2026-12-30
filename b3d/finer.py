# Trees grown the way trees grow: a trunk that forks and forks again, each branch bending a little towards the light, down to twigs as thin as a pencil. Bare in winter, with snow lying on the upper side; in leaf the rest of the year, in small loose clouds at the ends of the twigs.
def tubes(name,P,Q,R0,R1,C,n=5,mat=None):# many tubes at once
    P,Q,R0,R1,C=[np.asarray(a,float) for a in(P,Q,R0,R1,C)];m=len(P);d=Q-P;d/=np.linalg.norm(d,axis=1)[:,None]+1e-9;up=np.where(np.abs(d[:,2:3])>.95,np.array([[1.,0,0]]),np.array([[0,0,1.]]));u=np.cross(d,up);u/=np.linalg.norm(u,axis=1)[:,None]+1e-9;w=np.cross(d,u);a=np.arange(n)*2*math.pi/n
    k=(np.cos(a)[None,:,None]*u[:,None,:]+np.sin(a)[None,:,None]*w[:,None,:]);V=np.concatenate([P[:,None,:]+k*R0[:,None,None],Q[:,None,:]+k*R1[:,None,None]],1).reshape(-1,3);i=np.arange(n);j=(i+1)%n;F=np.stack([i,j,j+n,i+n],1)[None]+(np.arange(m)*2*n)[:,None,None];F=F.reshape(-1,4)
    me=bpy.data.meshes.new(name);me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype(np.float32).ravel());me.loops.add(len(F)*4);me.loops.foreach_set('vertex_index',F.ravel().astype(np.int32));me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(0,len(F)*4,4,dtype=np.int32));me.update(calc_edges=True);c=np.repeat(np.hstack([C,np.ones((m,1))]),n*4,axis=0).astype(np.float32);q=me.color_attributes.new('col','FLOAT_COLOR','CORNER');q.data.foreach_set('color',c.ravel());me.shade_smooth();me.materials.append(mat or S.M['V']);return me
def grow(seed,wide=1.,levels=8,trunk=.20,rad=.021,lean=0.,shoots=.45):# -> segments and twig ends, the whole tree one metre high
    r=random.Random(seed);SG=[];TP=[]
    def go(p,d,l,w,lv):
        n=(11 if lv<2 else 7) if lv<3 else 3 if lv<5 else 2
        for i in range(n):
            e=.045 if lv==0 else .075 if lv<3 else .17 if lv<4 else .24;d=(d+Vector((r.gauss(0,e),r.gauss(0,e),r.gauss(0,e*.7)+(.05 if lv else .02)))).normalized();q=p+d*(l/n);w1=w*(.93 if lv==0 and i==0 else .985 if lv<3 else .955);SG.append((p,q,w,w1,lv));p=q;w=w1
            if 1<lv<levels and i<n-1 and (lv>2 or i%2) and r.random()<shoots:side(p,d,l*r.uniform(.45,.7),w*.52,lv+1)
        if lv>=levels:TP.append((p,d));return
        k=3 if lv in(0,1) and r.random()<.7 else 2;a0=r.random()*6.283
        for i in range(k):
            t=r.uniform(.30,.55)*(1.15 if lv<2 else 1.)*wide*(.62 if i==0 and k==2 else 1.12);a=a0+i*6.283/k+r.uniform(-.4,.4);ax=d.orthogonal().normalized();ay=d.cross(ax);nd=(d*math.cos(t)+(ax*math.cos(a)+ay*math.sin(a))*math.sin(t)).normalized();f=(.80 if k==2 else .70)*(1.06 if i==0 else .90);go(p,nd,l*r.uniform(.74,.90)*(1. if lv else .92),w*f,lv+1)
    def side(p,d,l,w,lv):
        a=r.random()*6.283;t=r.uniform(.6,1.0);ax=d.orthogonal().normalized();ay=d.cross(ax);go(p,(d*math.cos(t)+(ax*math.cos(a)+ay*math.sin(a))*math.sin(t)).normalized(),l,w,lv)
    go(Vector((0,0,-.03)),Vector((lean,0,1)).normalized(),trunk,rad,0);top=max(q.z for _,q,*_ in SG);k=1/top;return[(p*k,q*k,a*k,b*k,lv) for p,q,a,b,lv in SG],[(p*k,d) for p,d in TP]
BARK=dict(spring=('#6a5a4d','#8a7663'),summer=('#5f5044','#7c6a58'),fall=('#5f5044','#7c6a58'),winter=('#6b5d52','#a08a76'),snow=('#5e534c','#8c7c70'))
def elm(i,leaf=None,wide=1.,dens=1.,size=.0115,levels=None,fine=1.):
    lv=levels or 6;SG,TP=grow(300+i,wide,lv,shoots=.34 if S.bare else .5);cA,cB=[np.array(lin(c)[:3]) for c in BARK[S.q]];rr=np.random.default_rng(i);P=[s[0] for s in SG];Q=[s[1] for s in SG];R0=np.maximum([s[2] for s in SG],.0021*fine);R1=np.maximum([s[3] for s in SG],.0018*fine);T_=np.clip(np.array([s[4] for s in SG])/lv,0,1)[:,None]**1.4;C=(cA*(1-T_)+cB*T_)*(.84+.32*rr.random((len(SG),1)));k_=np.array([s[4] for s in SG])<4;D_=np.array([q-p for p,q,*_ in SG]);P=np.array(P)-D_*.04;Q=np.array(Q)+D_*.04;out=[tubes(f'elma{i}',P[k_],Q[k_],R0[k_],R1[k_],C[k_],10),tubes(f'elm{i}',P[~k_],Q[~k_],R0[~k_],R1[~k_],C[~k_],5)]
    # the root flare
    b=Bag();w=SG[0][2]
    for k in range(6):a=k*1.047+i;b.tube((math.cos(a)*w*.42,math.sin(a)*w*.42,w*2.6),(math.cos(a)*w*1.55,math.sin(a)*w*1.55,-.010),w*.55,w*.40,BARK[S.q][0],7)
    o=b.obj(f'root{i}',S.M['V'],True);bpy.context.scene.collection.objects.unlink(o);out.append(o.data)
    if S.snow:
        A=[(p+Vector((0,0,a*.62+.0006)),q+Vector((0,0,c*.62+.0006)),a*.86+.0004,c*.86+.0004) for p,q,a,c,l in SG if abs((q-p).normalized().z)<.86 and a>.0011];out.append(tubes(f'elms{i}',[a[0] for a in A],[a[1] for a in A],[a[2] for a in A],[a[3] for a in A],np.tile([[.93,.96,1.]],(len(A),1)),4))
    if not S.bare:
        cols=np.array([lin(c)[:3] for c in(leaf or LEAF[S.q][:3])]);T=np.array([tuple(p) for p,_ in TP]);m=int(46*dens);n=len(T);c0=np.repeat(T,m,0);sp=.036;d=rr.normal(size=(n*m,3))*np.array([1,1,.8])*sp*.62;Pt=c0+d;ln=np.linalg.norm(d,axis=1)[:,None]+1e-6;nrm=d/ln+rr.normal(size=(n*m,3))*.6;nrm/=np.linalg.norm(nrm,axis=1)[:,None];a=np.cross(nrm,rr.normal(size=(n*m,3)));a/=np.linalg.norm(a,axis=1)[:,None]+1e-9;bb=np.cross(nrm,a);s=size*(.65+.7*rr.random(n*m))[:,None];V=np.stack([Pt-a*s,Pt-bb*s*.6,Pt+a*s,Pt+bb*s*.6],1).reshape(-1,3);clump=np.repeat(rr.integers(0,len(cols),n),m);pick=np.where(rr.random(n*m)<.7,clump,rr.integers(0,len(cols),n*m));k=(.66+.50*np.clip(Pt[:,2],0,1)**1.3)*(.84+.32*rr.random(n*m))*np.clip(.80+.22*(d[:,2]/sp),.62,1.2);C=np.clip(cols[pick]*k[:,None],0,1);me=bpy.data.meshes.new(f'elml{i}');F=len(V)//4;me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype(np.float32).ravel());me.loops.add(F*4);me.loops.foreach_set('vertex_index',np.arange(F*4,dtype=np.int32));me.polygons.add(F);me.polygons.foreach_set('loop_start',np.arange(0,F*4,4,dtype=np.int32));me.update(calc_edges=True);q=me.color_attributes.new('col','FLOAT_COLOR','CORNER');q.data.foreach_set('color',np.repeat(np.hstack([C,np.ones((len(C),1))]),4,axis=0).astype(np.float32).ravel());me.materials.append(S.M['L']);out.append(me)
    return out
def elms():
    if '_elm' not in S.T:
        L_=LEAF[S.q];fall=[['#e8892c','#d9682a','#f0a63a'],['#c93f2a','#dd5a30','#b83426'],['#f0b93a','#e6a22e','#f6cf5c'],['#d9552f','#ee9131','#c9482c'],['#b9a83f','#e0b63c','#8f9a4a']];S.T['_elm']=[elm(i,None if S.bare else fall[i] if S.q=='fall' else [L_[i%3],L_[(i+1)%3],L_[i%3]],(1.,1.12,.92,1.05,1.18)[i],1.,.0115 if S.q!='spring' else .0100) for i in range(5)]
    return S.T['_elm']
def nearelms():# the ones that frame the picture close by: finer leaves
    if '_elmn' not in S.T and S.bare:S.T['_elmn']=[elm(i+20,wide=1.1,levels=8,fine=.55) for i in range(3)]
    if '_elmn' not in S.T:
        L_=LEAF[S.q];fall=[['#e8892c','#d9682a','#f0a63a'],['#c93f2a','#dd5a30','#e8772f']];S.T['_elmn']=[elm(i+20,fall[i] if S.q=='fall' else [L_[i],L_[1-i],L_[i]],1.1,2.0,.0062) for i in range(2)]
    return S.T['_elmn']
def olds():# the old tree we stand under: every twig counts
    if '_old' not in S.T:L_=LEAF[S.q];S.T['_old']=[elm(40+i,['#e8892c','#d9682a','#f0a63a'] if S.q=='fall' else [L_[0],L_[1],L_[0]] if L_ else None,1.12,2.6,.0036,9 if S.bare else 8,.26) for i in range(2)]
    return S.T['_old']
_mt2=make_trees
def make_trees():_mt2();S.T['elm']=elms;S.T['elmn']=nearelms;S.T['oldtree']=olds
ALIAS.update(elm='tree',elmn='tree',oldtree='tree',oldwillow='willow')
