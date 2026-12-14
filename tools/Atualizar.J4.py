#!/usr/bin/env python3
"""J4: regional encounters and equipment. Local J3 APK only; no donor assets."""
import argparse, collections, copy, hashlib, json, os, re, shutil, subprocess, tempfile, traceback, zipfile
from pathlib import Path
import xml.etree.ElementTree as ET

BASE = "a4ec78e1b0cd5dda73742e979b1f72bc95319ebdbfa61c4875f30b81c54b46b1"
DEX = "1920899338ad860cd991db85e4a42386dd005f12bc0ded0c6025db04620b4452"
CERT = "ecf8e2d03d6021d43360e782a6e293791d2778b299cdfbcb43a30228ba99c6b5"
P = "assets/data/"
def need(ok, message):
    if not ok: raise ValueError(message)
def sha(path):
    h = hashlib.sha256()
    with open(path,"rb") as f:
        for b in iter(lambda:f.read(1048576),b""): h.update(b)
    return h.hexdigest()
def cert(path):
    r = subprocess.run(["apksigner","verify","--print-certs","--min-sdk-version","24",str(path)],capture_output=True,text=True)
    need(r.returncode == 0,"Assinatura invalida: "+r.stderr[-2000:])
    return [v.lower().replace(":","") for v in re.findall(r"Signer #\d+ certificate SHA-256 digest:\s*([0-9a-fA-F:]+)",r.stdout)]
def sig(n):
    n=n.upper()
    return n.startswith("META-INF/") and (n.endswith((".RSA",".DSA",".EC",".SF")) or n=="META-INF/MANIFEST.MF")
def table(z,n,enc):
    raw=z.read(P+n); lines=raw.decode(enc).splitlines()
    need(bool(lines),"Tabela vazia "+n)
    header=lines[0].split("\t")
    rows={l.split("\t")[0]:l.split("\t") for l in lines[1:] if l and not l.startswith("#")}
    return raw,header,rows
def append(raw, rows, enc):
    # Keep every original byte, including original BOM and line endings.
    if not rows:return raw
    codec="utf-16-le" if enc=="utf-16" and raw.startswith(b"\xff\xfe") else ("utf-16-be" if enc=="utf-16" and raw.startswith(b"\xfe\xff") else "utf-8")
    need(enc!="utf-16" or raw[:2] in (b"\xff\xfe",b"\xfe\xff"),"Loot sem BOM")
    text=raw.decode(enc)
    sep="\r\n" if "\r\n" in text else "\n"
    added=("" if text.endswith("\n") else sep)+sep.join("\t".join(r) for r in rows)+sep
    result=raw+added.encode(codec)
    need(result.startswith(raw),"Preservacao de tabela falhou")
    return result

# Only existing untagged encounter positions. A limited fraction is replaced;
# at least two ordinary encounters of every selected group remain.
# Faction, weapons, skill set, AI, geometry and original loot are unchanged.
GROUPS = [
 ("O7",("orc_shooter",),"istril_archer","Arqueiro Orc de Istril","Istril Orc Archer","Arquero orco de Istril",13,16,15384,3,2),
 ("O7",("orc_she_warr",),"istril_guard","Guerreira Orc de Istril","Istril Orc Warrior","Guerrera orca de Istril",11,14,15385,3,1),
 ("O7",("minotaur_oracle",),"istril_oracle","Oráculo de Istril","Istril Oracle","Oráculo de Istril",15,18,15384,3,1),
 ("P10",("sky_knight_archer",),"plateau_archer","Atiradora Veterana do Planalto","Veteran Plateau Archer","Arquera veterana de la meseta",19,24,15386,3,3),
 ("P10",("sky_knight_female","sky_knight_male"),"plateau_guard","Guarda Veterano do Planalto","Veteran Plateau Guard","Guardia veterano de la meseta",19,24,15385,3,2),
 ("P10_tower2",("blue_witch","blue_sorcerer"),"bastion_mystic","Místico Veterano do Bastião","Veteran Bastion Mystic","Místico veterano del bastión",20,25,15384,4,8),
 ("P10_cave",("inquisitor_male",),"bastion_inquisitor","Inquisidor Veterano","Veteran Inquisitor","Inquisidor veterano",18,22,15387,4,3),
 ("P10_cave",("devourer",),"bastion_devourer","Devorador das Masmorras","Dungeon Devourer","Devorador de las mazmorras",15,18,15387,2,1),
]
GEAR=[
 (15384,15370,"Capuz do Oráculo de Istril","Hood of the Istril Oracle","Capucha del oráculo de Istril","M",3,10,22,"0,8,0,0,0,10",9800),
 (15385,15371,"Grevas da Guarda Veterana","Veteran Guard Greaves","Grebas de la guardia veterana","W",5,14,0,"0,0,0,10,0,8",10800),
 (15386,15372,"Couraça do Batedor do Planalto","Plateau Scout Cuirass","Coraza del explorador de la meseta","R",4,13,0,"0,10,0,0,8,0",9500),
 (15387,15373,"Elmo da Vigília do Bastião","Bastion Vigil Helm","Yelmo de la vigilia del bastión","C",3,10,14,"0,0,0,12,0,8",9200),
]
def prepare(z, report):
    changes={}; records=[]; new_names=[]; new_creatures=[]; new_loot=[]; new_items=[]; new_text=[]
    braw,bh,bm=table(z,"rules/bestiary.txt","utf-8-sig")
    nraw,nh,nm=table(z,"rules/bestiary_names.txt","utf-8-sig")
    iraw,ih,im=table(z,"rules/items.txt","utf-8-sig")
    traw,th,tm=table(z,"rules/items_text.txt","utf-8-sig")
    lraw,lh,_=table(z,"rules/loot.txt","utf-16")
    need(bh[:22]==["spawn_ID","race","class","minlevel","maxlevel","weapon_id","defense","resist","movement","attributes","loot","sprite","Size","Skillset","AI","faction","gender","portrait","onDieConditions","onDieActions","onAggroSound","onDieSound"],"Schema bestiary inesperado")
    need(nh[:5]==["spawn_ID","name","name_ES","russian","PT"],"Schema nomes inesperado")
    need(ih[:12]==["item_ID","name","type","weaponstats","armor","resistances","traitBonus","attributes","value","icon","hp","mana"],"Schema itens inesperado")
    need(th[:9]==["item_ID","name","description","name_ES","description_ES","name_RU","desc_RU","name_PT","desc_PT"],"Schema textos inesperado")
    need(lh[:5]==["table","item_id","name*","chance","conditions"],"Schema loot inesperado")
    lootkeys={l.split("\t")[0] for l in lraw.decode("utf-16").splitlines()[1:] if l}
    for ident,template,pt,en,es,cl,armor,hp,mana,res,value in GEAR:
        key=str(ident)
        need(key not in im and key not in tm,"ID de item ocupado "+key)
        row=im[str(template)].copy()
        need(len(row)==len(ih) and row[ih.index("Classes")]==cl and row[2].startswith("armor_"),"Modelo item inesperado")
        for field in ("OnTake","OnTakeConditions","OnUse","Requisites","proc_type","proc_chance","proc_level","damage_bonus","damage_bonus_type","traitBonus","attributes"):
            need(not row[ih.index(field)],"Modelo possui efeito especial: "+field)
        for field,v in {"item_ID":key,"name":en,"armor":str(armor),"hp":str(hp),"mana":str(mana),"resistances":res,"value":str(value)}.items(): row[ih.index(field)]=v
        new_items.append(row)
        desc_en="Recovered from veteran encounters in the eastern territories."
        desc_es="Recuperado de encuentros veteranos en los territorios orientales."
        desc_pt="Recuperado de encontros veteranos nos territórios orientais."
        txt=[key]
        for idx in range(1,len(th),2):
            lang=th[idx]
            pair=(pt,desc_pt) if lang=="name_PT" else ((es,desc_es) if lang=="name_ES" else (en,desc_en))
            txt.extend(pair)
        need(len(txt)==len(th),"Colunas texto item divergentes")
        new_text.append(txt)
    maps={}
    for area,ids,slug,pt,en,es,lo,hi,gear,chance,cap in GROUPS:
        path=P+"tmx/"+area+".tmx"
        if path not in maps:
            raw=z.read(path); root=ET.fromstring(raw)
            maps[path]=(raw,root,{})
        raw,root,edits=maps[path]
        elig=[]
        for ob in root.findall(".//object"):
            if ob.get("type")!="spawn":continue
            props={v.get("name"):v.get("value","") for v in ob.findall("properties/property")}
            if set(props)-{"spawn","spawn_u","wander"}:continue
            group=(props.get("spawn"),props["spawn_u"]) if props.get("spawn_u") else (props.get("spawn"),)
            if group==ids:elig.append(ob)
        elig.sort(key=lambda o:int(o.get("id")))
        take=min(cap,len(elig)//3,max(0,len(elig)-2))
        if not take:
            records.append({"area":area,"grupo":slug,"elegiveis":len(elig),"alterados":0})
            continue
        tableid="ulj4_"+slug+"_loot"
        need(tableid not in lootkeys,"Loot ja existente")
        variants=[]
        for k,original in enumerate(ids):
            row=bm[original].copy()
            need(len(row)==len(bh) and not row[18] and not row[19] and row[15] in ("enemy","skyknight","beasts"),"Criatura protegida "+original)
            need(int(row[4])<=hi and int(row[3])<=lo,"Nivel original acima da proposta")
            key="ulj4_"+slug+("_"+str(k+1) if len(ids)>1 else "")
            need(key not in bm and key not in nm,"ID de criatura ocupado")
            row[0]=key;row[3]=str(lo);row[4]=str(hi)
            row[10]=(row[10]+";" if row[10] else "")+tableid
            new_creatures.append(row); variants.append(key)
            names=[key,en,es,en,pt]+[en]*(len(nh)-5);new_names.append(names)
        gr=next(g for g in GEAR if g[0]==gear)
        lootrow=[tableid,str(gear),gr[3],str(chance)]+[""]*(len(lh)-4)
        new_loot.append(lootrow)
        # Spread replacements through the ordered encounter list.
        for j in range(take):
            idx=(j+1)*len(elig)//(take+1)
            ob=elig[idx];oid=ob.get("id")
            need(oid not in edits,"Objeto duplicado")
            edits[oid]=dict(zip(("spawn","spawn_u"),zip(ids,variants)))
        records.append({"area":area,"grupo":slug,"elegiveis":len(elig),"alterados":take,"niveis":[lo,hi],"variantes":variants,"loot":gear,"chance":chance})
    total=sum(r["alterados"] for r in records)
    need(total>=8 and len(new_creatures)>=5,"Poucas correspondencias; revisar mapas antes de compilar")
    need({int(r[1]) for r in new_loot}=={g[0] for g in GEAR},"Equipamento sem fonte de loot")
    # Replace ONLY exact spawn properties inside selected XML object bytes.
    for path,(raw,root,edits) in maps.items():
        if not edits:continue
        seen=set()
        def object_patch(match):
            segment=match.group(0)
            head=segment.split(b">",1)[0]
            found=re.search(rb'\bid=["\'](\d+)["\']',head)
            if not found:return segment
            oid=found.group(1).decode()
            if oid not in edits:return segment
            need(oid not in seen,"Objeto repetido no XML");seen.add(oid)
            for prop,(old,new) in edits[oid].items():
                pattern=rb'(<property\s+name="'+prop.encode()+rb'"\s+value=")'+re.escape(old.encode())+rb'(")'
                segment,n=re.subn(pattern,lambda m:m.group(1)+new.encode()+m.group(2),segment)
                need(n==1,"Propriedade XML inesperada "+path+" "+oid)
            return segment
        patched=re.sub(rb'<object\b[^>]*(?:/>|>.*?</object>)',object_patch,raw,flags=re.S)
        need(seen==set(edits),"Objetos nao encontrados "+path)
        expected=copy.deepcopy(root)
        for ob in expected.findall(".//object"):
            for v in ob.findall("properties/property"):
                if ob.get("id") in edits and v.get("name") in edits[ob.get("id")]:
                    v.set("value",edits[ob.get("id")][v.get("name")][1])
        need(ET.tostring(ET.fromstring(patched))==ET.tostring(expected),"Delta XML nao autorizado")
        changes[path]=patched
    # Deepfrost supply and equipment availability: only existing commercial gear.
    ref=P+"tmx/G13_refuge.tmx";raw=z.read(ref);tree=ET.fromstring(raw)
    additions={"Refuge provisioner":["15320","15321","15325"],"Refuge armorer":["15324","15327","15328","15330"]}
    old=raw; shops=[]
    for ob in tree.findall(".//object"):
        name=ob.get("name")
        if name not in additions:continue
        prop=next(v for v in ob.findall("properties/property") if v.get("name")=="shop_items")
        prior=prop.get("value");stock=prior.split(",")
        for k in additions[name]:
            need(k in im and k not in stock,"Estoque inesperado "+k)
            stock.append(k)
        need(len(stock)<=20,"Estoque maior que referencia")
        new=",".join(stock)
        token=('name="shop_items" value="'+prior+'"').encode()
        need(raw.count(token)==1,"Estoque ambíguo")
        raw=raw.replace(token,('name="shop_items" value="'+new+'"').encode(),1)
        prop.set("value",new);shops.append({"nome":name,"adicionados":additions[name]})
    need(len(shops)==2 and ET.tostring(ET.fromstring(raw))==ET.tostring(tree),"Delta refugio inesperado")
    changes[ref]=raw
    for path,raw,rows,enc in [
        ("rules/bestiary.txt",braw,new_creatures,"utf-8-sig"),("rules/bestiary_names.txt",nraw,new_names,"utf-8-sig"),
        ("rules/items.txt",iraw,new_items,"utf-8-sig"),("rules/items_text.txt",traw,new_text,"utf-8-sig"),("rules/loot.txt",lraw,new_loot,"utf-16")]:
        changes[P+path]=append(raw,rows,enc)
    report["conteudo"]={"encontros":records,"posicoes_alteradas":total,"novas_variantes":len(new_creatures),
        "loot_adicionado":len(new_loot),"equipamentos":[{"id":g[0],"nome":g[2],"classe":g[5],"valor_base":g[-1]} for g in GEAR],
        "estoques_refugio":shops,"arquivos":sorted(changes)}
    return changes

def verify(base,out,changes):
    with zipfile.ZipFile(base) as a,zipfile.ZipFile(out) as b:
        need(b.testzip() is None and len(b.namelist())==len(set(b.namelist())),"ZIP final invalido")
        na={n for n in a.namelist() if not sig(n)};nb={n for n in b.namelist() if not sig(n)}
        need(na==nb and set(changes)<=na,"Inventario alterado")
        for n in na:
            need(b.read(n)==(changes[n] if n in changes else a.read(n)),"Delta divergente "+n)
def main():
    parser=argparse.ArgumentParser();parser.add_argument("--root",type=Path,default=Path.home()/"storage/downloads/Unchated_Lands");parser.add_argument("--check",action="store_true");parser.add_argument("--keystore",type=Path);parser.add_argument("--senha-arquivo",type=Path);parser.add_argument("--alias");args=parser.parse_args()
    root=args.root; base=root/"APKs/UL.0.4.J3.apk"; reports=root/"Relatorios";reports.mkdir(parents=True,exist_ok=True)
    for i in range(1,1000):
        tag="J4" if i==1 else "J4."+str(i)
        dest=root/"APKs"/("UL.0.4."+tag+".apk")
        rp=reports/("Dif."+tag+".json")
        if dest.exists() or dest.with_suffix(".apk.partial").exists():continue
        try:
            with rp.open("x") as f:json.dump({"estado":"em_execucao"},f)
            break
        except FileExistsError:continue
    else:raise ValueError("Limite de tentativas")
    report={"revisao":tag,"estado":"bloqueado","android":"pendente","etapa":"base","base_sha256":BASE,"dex_sha256":DEX,
        "limites":["Sem novos mapas, artes, DEX ou controles. Mudanca de encontros locais e estoques.","Compilacao e homologacao fisica ainda necessarias."]}
    try:
        need(base.is_file() and sha(base)==BASE,"Base J3 divergente")
        with zipfile.ZipFile(base) as a:
            need(a.testzip() is None and len(a.namelist())==len(set(a.namelist())),"Base ZIP invalida")
            need(hashlib.sha256(a.read("classes.dex")).hexdigest()==DEX,"DEX divergente")
            report["etapa"]="validacao_recursos"
            changes=prepare(a,report)
        report["hashes_recursos"]={n:hashlib.sha256(v).hexdigest() for n,v in changes.items()}
        print(json.dumps(report["conteudo"],ensure_ascii=False,indent=2),flush=True)
        if args.check:
            report.update(estado="verificacao_local",etapa="concluido")
            return
        need(shutil.which("apksigner"),"apksigner nao encontrado")
        ks=args.keystore;pw=args.senha_arquivo;need(ks is not None and pw is not None and args.alias,"Parametros locais de assinatura ausentes")
        need(ks.is_file() and pw.is_file(),"Chave local ausente");need(cert(base)==[CERT],"Certificado base divergente")
        cache=Path.home()/".cache/unchated-j4";cache.mkdir(parents=True,exist_ok=True)
        with tempfile.TemporaryDirectory(dir=cache,prefix=tag+"-") as td:
            u=Path(td)/"unsigned.apk";s=Path(td)/"signed.apk"
            report["etapa"]="empacotamento"
            with zipfile.ZipFile(base) as a,zipfile.ZipFile(u,"x") as b:
                for x in a.infolist():
                    if not sig(x.filename):b.writestr(x,changes[x.filename] if x.filename in changes else a.read(x))
            verify(base,u,changes)
            report["etapa"]="assinatura"
            result=subprocess.run(["apksigner","sign","--ks",str(ks),"--ks-key-alias",args.alias,"--v1-signing-enabled","true","--v2-signing-enabled","true","--out",str(s),"--ks-pass","file:"+str(pw),str(u)],capture_output=True,text=True)
            need(result.returncode==0,"Falha de assinatura: "+result.stderr[-3000:]);need(cert(s)==[CERT],"Certificado final divergente")
            verify(base,s,changes)
            report["etapa"]="publicacao"; expected=sha(s);partial=dest.with_suffix(".apk.partial")
            with s.open("rb") as a,partial.open("xb") as b:
                shutil.copyfileobj(a,b,1048576);b.flush();os.fsync(b.fileno())
            need(sha(partial)==expected and not dest.exists(),"Copia final divergente")
            partial.rename(dest)
            report.update(estado="candidato_assinado",etapa="concluido",sha256=expected,apk=str(dest),certificado_sha256=[CERT],arquivos_alterados=sorted(changes),arquivos_adicionados=[])
            print("APK:",dest)
    except Exception as e:
        report.update(erro=str(e),traceback=traceback.format_exc()[-10000:]);print("BLOQUEADO:",e)
    finally:
        rp.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8");print("Relatorio:",rp)
    return 0 if report["estado"]!="bloqueado" else 1
if __name__=="__main__":
    raise SystemExit(main())
