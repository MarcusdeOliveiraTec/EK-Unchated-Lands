#!/usr/bin/env python3
"""Alpha 0.2 cumulativa. Base REV10.4 e arte aprovada 0.1b.
ENB opcional, somente a partir de cópia local autorizada. Sem dependências externas.
"""
import argparse, collections, hashlib, json, re, struct, zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import Atualizar_UNCHATED_ALPHA_0_1 as a1
import Atualizar_UNCHATED_ALPHA_0_1b as a1b
ROOT='assets/data/'
ENB_SHA='06475fc53ee31de030ea1bfbbabcd688dcf785b6bffe0973c50772ed7f5f9037'
SPRITES=('batrax','batrax_red','manticore','wyvern','wyvern_red','wyvern_white')
SOUNDS=('drako1','drako2','imp1','imp2','imp3','manti','rat1','rat2','rat3')
# Somente recipientes comuns explicitamente auditados. Não altera tabela de inimigos.
TARGETS={
 'D8_tower2.tmx': {'4':('consumables_16','ul_consumables')},
 'G11_dungeon.tmx': {'26':('outlaw','ul_outlaw_corpse'),'31':('consumables_16','ul_consumables')},
 'H6_cave.tmx': {None:('rock_golem','ul_golem_chest')},
 'H7_tomb.tmx': {'15':('consumables_16','ul_consumables')},
 'J12_castle.tmx': {str(i):('ice_imp','ul_ice_chest') for i in range(245,249)},
 'N7.tmx': {'14':('rock_golem','ul_golem_chest')},
 'O7.tmx': {'144':('rock_golem','ul_golem_chest')},
 'P8_mine.tmx': {'11':('rock_golem','ul_golem_chest')},
 'P9_tomb.tmx': {'23':('rock_golem','ul_golem_chest')},
 'P10_cave.tmx': {'49':('inqui_chest','ul_inqui_chest')},
 'G10_tunnels.tmx': {None:('dungeon_chest_1','ul_tunnel_chest')},
}
# Ouro: convenção negativa já utilizada pelo motor. Mantém todos os drops originais.
GOLD={'ul_consumables':'-5','ul_outlaw_corpse':'-6','ul_golem_chest':'-5','ul_ice_chest':'-4','ul_inqui_chest':'-10','ul_tunnel_chest':'-2'}
LOOT=ROOT+'rules/loot.txt'

def require(ok,msg):
    if not ok: raise ValueError(msg)

def parse_loot(raw):
    out=collections.defaultdict(list)
    for line in raw.decode('utf-16').splitlines()[1:]:
        c=line.split('\t')
        if len(c)>=5: out[c[0]].append(c)
    return out

def props(o):
    return {p.get('name'):p.get('value',p.text) for p in o.findall('properties/property')}

def inventory(z,changes):
    tables=parse_loot(changes.get(LOOT,z.read(LOOT)))
    result=collections.Counter(); unresolved=[]
    for n in z.namelist():
        if not n.endswith('.tmx'): continue
        for o in ET.fromstring(changes.get(n,z.read(n))).iter('object'):
            if o.get('type')!='container': continue
            result['total']+=1; p=props(o); t=p.get('loot_table')
            if not t:
                result['fixed_only']+=1
                require(p.get('items') or p.get('gold'), 'Recipiente sem fonte: '+n)
                continue
            result['with_table']+=1
            rows=[row for key in t.split(',') for row in tables.get(key.strip(),[])]
            if any(row[3]=='100' and not row[4] for row in rows) or p.get('items') or p.get('gold'):
                result['configured_reward']+=1
            else:
                result['no_unconditional_reward']+=1
                unresolved.append({'map':n.rsplit('/',1)[-1],'id':o.get('id'),'properties':p})
    return dict(result),unresolved

def loot_patch(z,changes):
    before,unresolved=inventory(z,changes)
    require(before['total']==1345 and before['no_unconditional_reward']==39,'Inventário 0.1b inesperado')
    old=changes[LOOT]; tables=parse_loot(old); new_rows=[]; selected=[]; pairs={}
    for fn, targets in TARGETS.items():
        n=ROOT+'tmx/'+fn; raw=z.read(n); seen=set()
        def sub(m):
            block=m.group(); o=ET.fromstring(block)
            if o.get('type')!='container':return block
            ident=o.get('id'); p=props(o)
            if ident not in targets or p.get('loot_table')!=targets[ident][0]:return block
            require(ident not in seen, 'Objeto duplicado: '+fn)
            require(set(p)=={'icon','loot_table','name'}, 'Recipiente protegido: '+fn)
            src,dst=targets[ident]; seen.add(ident); pairs[dst]=src
            oldprop=('name="loot_table" value="'+src+'"').encode(); newprop=('name="loot_table" value="'+dst+'"').encode()
            require(block.count(oldprop)==1,'Formato XML inesperado: '+fn)
            changed=block.replace(oldprop,newprop)
            require(changed.replace(newprop,oldprop)==block,'Mudança XML extra')
            selected.append({'map':fn,'id':ident,'icon':p['icon'],'old':src,'new':dst,'gold_id':GOLD[dst]})
            return changed
        out=re.sub(rb'<object\b[^>]*\btype="container"[^>]*?(?<!/)>.*?</object>',sub,raw,flags=re.S)
        require(seen==set(targets),'Objetos não encontrados: '+fn+str(seen))
        ET.fromstring(out);changes[n]=out
    for dst,src in sorted(pairs.items()):
        require(dst not in tables,'ID de tabela ocupado')
        new_rows.append([dst,GOLD[dst],'Gold','100','','','',''])
        if src=='dungeon_chest_1':
            require(src not in tables,'Tabela ausente mudou')
            new_rows.append([dst,'5000','Potion of Light Healing','15','','','',''])
        else:
            require(src in tables,'Tabela original ausente')
            for row in tables[src]:new_rows.append([dst]+row[1:])
    changes[LOOT]=old+''.join('\t'.join(row)+'\r\n' for row in new_rows).encode('utf-16-le')
    require(all(parse_loot(changes[LOOT])[k]==v for k,v in tables.items()),'Tabela original alterada')
    after,remaining=inventory(z,changes)
    require(len(selected)==15 and after['no_unconditional_reward']==24,'Contagem de recipientes divergente')
    return {'before':before,'after':after,'modified':selected,'remaining':remaining,'new_tables':sorted(pairs),'new_rows':len(new_rows)}

def pool_strings(raw):
    p=12; typ,h,size,count,styles,flags,start,style=struct.unpack_from('<HHIIIIII',raw,p)
    require(typ==1 and h==28 and styles==0 and flags==256 and style==0,'String pool inesperado')
    offsets=struct.unpack_from('<'+'I'*count,raw,p+h)
    def length(pos):
        x=raw[pos];return (((x&127)<<8)|raw[pos+1],pos+2) if x&128 else (x,pos+1)
    values=[]; spans=[]
    for offset in offsets:
        pos=p+start+offset; chars,q=length(pos); n,q=length(q)
        require(raw[q+n]==0,'String sem terminador');values.append(raw[q:q+n].decode('utf-8'));spans.append((pos,q+n+1))
    return values,spans

def label_patch(raw):
    values,spans=pool_strings(raw); old='Exiled Kingdoms Reforged '; new='Unchated Lands'
    require(values[256]==old and values.count(old)==1,'Rótulo inesperado')
    p,end=spans[256]; require(all(not (p<=s<end) for i,(s,e) in enumerate(spans) if i!=256),'Pool sobreposto')
    # Substituição dentro do espaço original, mantendo todos os offsets e tamanhos.
    b=new.encode(); entry=bytes((len(new),len(b)))+b+b'\0';require(len(entry)<=end-p,'Rótulo excede espaço')
    out=raw[:p]+entry.ljust(end-p,b'\0')+raw[end:]
    expected=values[:];expected[256]=new
    require(pool_strings(out)[0]==expected and len(out)==len(raw),'Pool ou tamanho alterado indevidamente')
    return out

def prepare(base,art,enb=None):
    require(a1.sha(base)==a1.BASE_SHA,'Use REV10.4 assinada original')
    with zipfile.ZipFile(base) as z:
        require(z.testzip() is None and len(z.namelist())==len(set(z.namelist())),'Base inválida')
        changes=a1.patch(z);require(len(changes)==19,'Patch 0.1 divergente')
        for n,(name,size,digest) in a1b.ART.items():
            b=(art/name).read_bytes();require(hashlib.sha256(b).hexdigest()==digest and a1b.png_size(b)==size,'Arte inválida: '+name);changes[n]=b
        audit=loot_patch(z,changes)
        changes['resources.arsc']=label_patch(z.read('resources.arsc'))
        imported=[]
        if enb:
            require(a1.sha(enb)==ENB_SHA,'ENB incompatível ou incompleto')
            with zipfile.ZipFile(enb) as e:
                require(e.testzip() is None,'ENB corrompido')
                for kind,names,ext in [('sprites',SPRITES,'.png'),('sounds',SOUNDS,'.mp3')]:
                    for name in names:
                        path=ROOT+kind+'/'+name+ext;b=e.read(path);old=z.read(path)
                        require(b!=old,'Recurso idêntico: '+path)
                        if kind=='sprites':require(a1b.png_size(b)==a1b.png_size(old)==(1260,1540),'Sprite incompatível')
                        changes[path]=b;imported.append({'path':path,'sha256':hashlib.sha256(b).hexdigest()})
        report={'version':'0.2-alpha','base_sha256':a1.BASE_SHA,'loot':audit,'label':'Unchated Lands','package':'net.ralexander.reforged','enb_imports':imported,'modified_files':sorted(changes),'physical_test':'pending'}
    require(len(changes)==35+len(imported),'Quantidade de alterações inesperada')
    return changes,report

def verify(base,dest,changes):
    with zipfile.ZipFile(base) as x,zipfile.ZipFile(dest) as y:
        require(y.testzip() is None,'CRC inválido'); expected={n for n in x.namelist() if not a1.sig_file(n)}
        require(expected=={n for n in y.namelist() if not a1.sig_file(n)},'Entradas alteradas')
        require({n for n in expected if x.read(n)!=y.read(n)}==set(changes),'Diff inesperado')
        require(all(y.read(n)==b for n,b in changes.items()),'Conteúdo divergente')
        for n in ['classes.dex','AndroidManifest.xml']+[ROOT+f'ui/splash{i}.png' for i in range(1,4)]:require(x.read(n)==y.read(n),'Recurso protegido: '+n)
        require(pool_strings(y.read('resources.arsc'))[0][256]=='Unchated Lands','Rótulo não aplicado')

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('apk',type=Path);p.add_argument('--arte',type=Path,default=Path(__file__).resolve().parent/'arte');p.add_argument('--saida',type=Path,default=Path('UNCHATED_ALPHA_0_2'));p.add_argument('--enb',type=Path);p.add_argument('--autoriza-recursos-enb',action='store_true');p.add_argument('--verificar',action='store_true');p.add_argument('--keystore',type=Path);p.add_argument('--alias',default='reforgedptbr');p.add_argument('--senha-arquivo',type=Path);a=p.parse_args()
    if a.enb and not a.autoriza_recursos_enb:p.error('Confirme permissão de uso local dos recursos ENB com --autoriza-recursos-enb')
    changes,report=prepare(a.apk,a.arte,a.enb)
    print('Recipientes:',report['loot']['before'],'->',report['loot']['after']);print('Arquivos alterados:',len(changes),'ENB:',len(report['enb_imports']))
    if a.verificar:return
    a.saida.mkdir(parents=True,exist_ok=True);dest=a.saida/'Unchated_Lands_0_2_ALPHA_nao_assinado.apk';a1.build(a.apk,dest,changes);verify(a.apk,dest,changes);report['unsigned_sha256']=a1.sha(dest);report['static_validation']='OK'
    if a.keystore:
        signed=a.saida/'Unchated_Lands_0_2_ALPHA_assinado.apk';a1.sign(a.apk,dest,signed,a);verify(a.apk,signed,changes);report['signed_sha256']=a1.sha(signed)
    (a.saida/'relatorio_alpha_0_2.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print('Concluído:',a.saida)
if __name__=='__main__':main()
