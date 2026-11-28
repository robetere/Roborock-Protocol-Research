"""Extended offline v96 literal, adjacent-write and switch inventory. No VM execution.

The output is a local review ledger, not a complete enum dictionary.
Names and source offsets are included; literal values are not exported.
"""
import collections, hashlib, json, re, struct, sys
from pathlib import Path
FMT=',BHHHH,BHHII,B,BB,BHHH,BHHI,BH,BB,II,BB,BB,BB,BB,'+','.join(['BBB']*23)+',BB,BB,BBB,BBB,BB,BBB,BHB,BBB,BHB,BBB,BBH,B,B,B,BBI,I,I,BBBB,BBBH,BBBI,BBBH,BBBI,BBBH,BBBI,BBBH,BBBI,BBB,BBH,BBI,BBH,BBI,BBB,BBI,BBBB,BBH,BBI,BBB,BBB,BBB,BBBBB,BBBB,BBBBB,BBB,BBB,BBB,BBH,BBBB,BBBBB,BBBBBB,BBI,BBI,BBI,BBB,BBI,BB,B,B,BBB,B,BB,,,H,BBH,BBI,BBH,BBI,BBH,BBI,BBB,BBB,BB,BI,BB,Bi,Bd,BH,BI,BH,BI,B,B,B,B,B,B,BB,B,BB,BB,BB,BB,BBB,BB,B,BIII,BIiII,,BB,,BBH,BBI,BB,BBB,BB,b,i,bB,iB,bB,iB,bB,iB,b,i,'+','.join(['bBB','iBB']*20)+','+','.join(['BBB']*14)
FMTS=FMT.split(',')
STYLE=re.compile(r'^(?:(?:min|max)?(?:width|height)|(?:padding|margin|border|shadow|font|flex|lineHeight|letterSpacing|elevation|opacity|zIndex|gap|top|bottom|left|right).*)$',re.I)

def scan(b, include_fingerprints=False):
    if len(b)<128 or struct.unpack_from('<QI',b)!=(0x1f1903c103bc1fc6,96):
        raise ValueError('Hermes v96 only')
    if struct.unpack_from('<I',b,32)[0]!=len(b):
        raise ValueError('length mismatch')
    fn,sk,ids,sc,ov,storage=struct.unpack_from('<6I',b,40)
    o=128+16*fn+4*sk+4*ids;so=o+4*sc+8*ov
    if so+storage>len(b):raise ValueError('string table exceeds file')
    ss=[]
    for i in range(sc):
        v=struct.unpack_from('<I',b,o+4*i)[0];utf=v&1;off=(v>>1)&0x7fffff;n=v>>24
        if n==255:
            if off>=ov:raise ValueError('invalid overflow string')
            off,n=struct.unpack_from('<II',b,o+4*sc+off*8)
        if off+n*(2 if utf else 1)>storage:raise ValueError('string exceeds storage')
        ss.append(b[so+off:so+off+n*(2 if utf else 1)].decode('utf-16le' if utf else 'utf-8','replace'))
    align=lambda x:(x+3)&~3
    arr=align(so+storage);asz,ksz,vsz=struct.unpack_from('<III',b,80);ko=align(arr+asz);vo=align(ko+ksz)
    if vo+vsz>len(b):raise ValueError('literal buffer exceeds file')
    keys=b[ko:ko+ksz];vals=b[vo:vo+vsz]
    def lit(buf,off,n):
        out=[];p=off
        while len(out)<n:
            x=buf[p];p+=1;t=(x>>4)&7;l=x&15
            if x&128:l=l*256+buf[p];p+=1
            if not l:raise ValueError('empty run')
            for _ in range(l):
                f={3:'d',4:'I',5:'H',6:'B',7:'i'}.get(t)
                if f:
                    v=struct.unpack_from('<'+f,buf,p)[0];p+=struct.calcsize(f)
                    if t in (4,5,6):v=ss[v]
                else:v={0:None,1:True,2:False}[t]
                out.append(v)
        return out[:n]
    rows=[];switches=[];errors=[];extra=[];writes=[];stats=collections.Counter();widths=[struct.Struct('<'+x) for x in FMTS]
    for j in range(fn):
        a,c,d,e=struct.unpack_from('<4I',b,128+16*j);start=a&0x1ffffff;size=c&0x7fff
        if e&0x20000000:
            start,_,size,*_=struct.unpack_from('<7I',b,(a&0xffff)|((d&0xffff)<<16))
        end=start+size;p=start;ins=[]
        if not size or start<128+16*fn or end>len(b):errors.append(j);continue
        while p<end:
            op=b[p]
            if op>=len(widths) or p+1+widths[op].size>end:break
            q=widths[op];ins.append((p-start,op,q.unpack_from(b,p+1)));p+=1+q.size
        if p!=end:errors.append(j);continue
        stats['functions']+=1
        for i,(off,op,v) in enumerate(ins):
            if op==133:
                switches.append([j,off])
                _,rel,default,lo,hi=v
                tab=align(start+off+rel)
                count=hi-lo+1
                boundaries={p for p,_,_ in ins}
                valid=0<count<=100000 and tab>=0 and tab+4*count<=len(b)
                targets=[]
                if valid:
                    targets=[off+x for x in struct.unpack_from("<"+"i"*count,b,tab)]
                    valid=all(x in boundaries for x in targets) and off+default in boundaries
                extra.append(dict(function=j,offset=off,kind="switch",minimum=lo,maximum=hi,
                                  entries=count,distinct_targets=len(set(targets)),targets_on_boundary=valid))
            if op in (5,6) and 2<=v[2]<=200:
                try:
                    items=lit(b[arr:arr+asz],v[3],v[2])
                    extra.append(dict(function=j,offset=off,kind="array",types=sorted(set(type(x).__name__ for x in items)),entries=len(items)))
                except (ValueError,IndexError,KeyError,struct.error):
                    stats["array_errors"]+=1
            if op in (59,60,63,64,65,66,67) and i:
                # Adjacent constant/write candidate only; not a data-flow proof.
                po,pp,pv=ins[i-1]
                if pp in (110,111,112,115,116,119,120,121,122) and pv[0]==v[1] and v[-1]<len(ss):
                    writes.append(dict(function=j,offset=off,constant_offset=po,constant_opcode=pp))
            if op not in (1,2) or not 2<=v[2]<=200:continue
            try:obj=dict(zip(lit(keys,v[3],v[2]),lit(vals,v[4],v[2])))
            except (ValueError,IndexError,KeyError,struct.error):
                stats['literal_errors']+=1;continue
            if len(obj)!=v[2]:continue
            if all(type(x) is int for x in obj.values()):kind='integer'
            elif all(type(x) is str for x in obj.values()):kind='string'
            else:kind='other'
            name=None;assignment=None
            for off2,op2,v2 in ins[i+1:i+5]:
                if op2 in (59,60,63,64,65) and v2[1]==v[0] and v2[-1]<len(ss):
                    if re.fullmatch(r'[A-Za-z_$][\w$]*',ss[v2[-1]]):
                        name=ss[v2[-1]];assignment=off2
                    break
                if op2 not in (110,111,112,115,116,117,118,119,120,121,122):break
            ks=list(obj)
            if all(isinstance(k,str) and STYLE.fullmatch(k) for k in ks):bucket='layout_like'
            elif set(ks)=={'a','k','ix'}:bucket='animation_like'
            else:bucket='review'
            row=dict(function=j,offset=off,kind=kind,name=name,assignment_offset=assignment,entries=len(obj),bucket=bucket)
            if include_fingerprints:
                for sort,key in ((True,"content_fingerprint"),(False,"ordered_fingerprint")):
                    canonical=json.dumps(obj,sort_keys=sort,ensure_ascii=True,separators=(",",":"))
                    row[key]=hashlib.sha256(canonical.encode()).hexdigest()
            rows.append(row)
    return dict(sha256=hashlib.sha256(b).hexdigest(),functions=fn,decoded=stats['functions'],errors=errors,literal_errors=stats['literal_errors'],rows=rows,switch_sites=switches,extra=extra,writes=writes,array_errors=stats['array_errors'])

if __name__=='__main__':
    p=Path(sys.argv[1])
    if p.stat().st_size>256*1024*1024:raise ValueError('bundle exceeds size limit')
    result=scan(p.read_bytes());print(json.dumps(result,indent=2))
