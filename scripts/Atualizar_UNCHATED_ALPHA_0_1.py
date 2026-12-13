#!/usr/bin/env python3
"""Unchated Lands 0.1 Alpha — patch local reproduzível; Python 3.9+.
Não contém APK, recursos gráficos, DEX, chave ou senha.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, tempfile, zipfile
from pathlib import Path

BASE_SHA = "9f18edc9161610a74f329b61ca3f49d1612b8572ddd6a325fd9d428ab1f348e5"
CERT = "ecf8e2d03d6021d43360e782a6e293791d2778b299cdfbcb43a30228ba99c6b5"
ROOT = "assets/data/"
# Mantém ID, nível, atributos, IA, facção, loot e eventos. Só apresentação.
NPC = {
 "bandit_bitch": ("Outlaw", "Forajida", "Разбойница", "Salteadora", "female_purple_ssword", "hey2", None),
 "bandit_bitch_good": ("Mercenary", "Mercenaria", "Наёмница", "Mercenária", "female_purple_ssword", "hey2", None),
 "bandit_bitch_good_2": ("Mercenary", "Mercenaria", "Наёмница", "Mercenária", "female_leather", "hey2", None),
 "bandit_bitch_good_3": ("Mercenary", "Mercenaria", "Наёмница", "Mercenária", "female_purple_ssword", "hey2", None),
 "bandit_bitch_neutral": ("Informant", "Informante", "Осведомительница", "Informante", "female_blue", "", "142"),
 "bandit_bitch_neutral_2": ("Guide", "Guía", "Проводница", "Guia", "female_red", "", "143"),
 "bandit_bitch_neutral_3": ("Gatekeeper", "Portera", "Привратница", "Guardiã", "female_white", "", "144"),
 "good_bitch_1": ("Mercenary", "Mercenaria", "Наёмница", "Mercenária", "female_leather", "hey2", None),
 "good_bitch_2": ("Mercenary", "Mercenaria", "Наёмница", "Mercenária", "female_purple_ssword", "hey2", None),
 "bandit_sport": ("Brigand", "Bandido", "Разбойник", "Brutamontes", "male_black_ssword", "hey3;bandos1;bandos5", None),
 "bandit_sport_good": ("Brawler", "Luchador", "Боец", "Lutador", "male_leather", "hey3;bandos1;bandos5", None),
 "pimp": ("Gang Leader", "Jefe de banda", "Главарь банды", "Líder de Bando", "male_tunic_purple", "bandos1;bandos5", None),
}
ITEM = {
 "10106": ("Bone Knife","Cuchillo de hueso","Костяной нож","Faca de Osso",
           "A crude, lightweight blade.","Una hoja rudimentaria y ligera.","Грубый лёгкий клинок.","Uma lâmina rudimentar e leve."),
 "10107": ("Training Dagger","Daga de entrenamiento","Тренировочный кинжал","Adaga de Treino",
           "A blunt practice blade.","Una hoja de práctica sin filo.","Тупой тренировочный клинок.","Uma lâmina de treino sem fio."),
 "10108": ("Summon Outlaw","Invocar forajida","Призыв разбойницы","Invocar Salteadora",
           "Summons a temporary ally.","Invoca una aliada temporal.","Призывает временную союзницу.","Invoca uma aliada temporária."),
 "10109": ("Training Trousers","Pantalones de entrenamiento","Тренировочные штаны","Calças de Treino",
           "Simple trousers for combat practice.","Pantalones sencillos para practicar combate.","Простые штаны для тренировок.","Calças simples para prática de combate."),
 "10110": ("Padded Trousers","Pantalones acolchados","Стёганые штаны","Calças Acolchoadas",
           "Padded clothing for travel.","Ropa acolchada para viajar.","Стёганая одежда для путешествий.","Vestuário acolchoado para viagens."),
 "10111": ("Warrior's Ration","Ración del guerrero","Паёк воина","Ração do Guerreiro",
           "Adds +5 melee damage for 20 seconds.","Añade +5 al daño cuerpo a cuerpo durante 20 segundos.","Даёт +5 к урону в ближнем бою на 20 секунд.","Concede +5 de ataque corpo a corpo por 20 segundos."),
}
LOOT_GOLD = {"bandit_chest_4":"-5","bandit_chest_3":"-4","bandit_chest_tu":"-3","bandit_chest_or":"-4","bandit_sport_chest":"-3"}
def sha(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
    return h.hexdigest()
def rows(raw, change):
    enc="utf-16-le" if raw.startswith(b"\xff\xfe") else "utf-8"
    bom=b"\xff\xfe" if enc=="utf-16-le" else b"\xef\xbb\xbf" if raw.startswith(b"\xef\xbb\xbf") else b""
    text=raw[len(bom):].decode(enc)
    result=[]
    for idx,line in enumerate(text.splitlines(keepends=True)):
        end="\r\n" if line.endswith("\r\n") else "\n" if line.endswith("\n") else "\r" if line.endswith("\r") else ""
        body=line[:-len(end)] if end else line
        cols=body.split("\t")
        replacement=change(idx,cols)
        result.append(("\t".join(replacement) if replacement is not None else body)+end)
    return bom+"".join(result).encode(enc)
def patch(z):
    changes={}
    def apply(path,fn):
        key=ROOT+path; original=z.read(key); updated=rows(original,fn)
        if updated!=original: changes[key]=updated
    def npc_data(i,c):
        if i and c[0] in NPC:
            v=NPC[c[0]]; assert len(c)>=22
            c[11]=v[4]; c[20]=v[5]
            if v[6] is not None: c[17]=v[6]
            # Armas internas mantêm IDs e mesmos atributos; nomes/ícones adequados abaixo.
        return c
    def npc_names(i,c):
        if i and c[0] in NPC: c[1:5]=NPC[c[0]][:4]
        return c
    apply("rules/bestiary.txt",npc_data)
    apply("rules/bestiary_names.txt",npc_names)
    def item_data(i,c):
        if i and c[0] in ITEM:
            c[1]=ITEM[c[0]][0]
            if c[0] in ("10106","10107"): c[9]="weapon_dagger"
        return c
    def item_names(i,c):
        if i and c[0] in ITEM:
            v=ITEM[c[0]]
            c[1:9]=[v[0],v[4],v[1],v[5],v[2],v[6],v[3],v[7]]
            # Retira traduções claramente incompatíveis dos idiomas adicionais,
            # substituindo por inglês coerente em vez de prometer tradução inexistente.
            for j in range(9,len(c),2):
                if j+1<len(c): c[j:j+2]=[v[0],v[4]]
        return c
    def weapon(i,c):
        if i and c[0] in ("dildo","dumbbell"): c[1]=ITEM["10106" if c[0]=="dildo" else "10107"][0]
        return c
    apply("rules/items.txt",item_data); apply("rules/items_text.txt",item_names); apply("rules/weapons.txt",weapon)
    def guide(i,c):
        if i and c[0]=="HARLOT_GUIDE": c[1:5]=["Guide","Guía","Проводница","Guia"]
        return c
    apply("ui/strings/names.txt",guide)
    # Os encontros antigos continuam presentes para saves já criados, mas as novas
    # ofertas são substituídas por viajantes civis, sem cobrança, viagem ou perda.
    def spawns(i,c):
        if i and len(c)>5 and c[5] in ("night_harlot1","night_harlot2","night_harlot3"):
            c[0]="villager_female_white"; c[1]="TOWNSMAN"; c[4]="144"
            # conserva tag e diálogo neutro, bem como raridade e faixa de nível.
        return c
    for name in ("ng_tavern","night_varsilia"): apply("world/spawntables/"+name+".txt",spawns)
    def night(i,c):
        if i and c[0]:
            assert len(c)>=7
            c[2]="Safe travels." if c[1]=="Q" else "Farewell."
            c[3]="Buen viaje." if c[1]=="Q" else "Adiós."
            c[4]="0"; c[5]=""; c[6]=""
        return c
    def night_pt(i,c):
        if i and c[0]: c[0]="Boa viagem." if i==1 else "Até logo."
        return c
    for n in range(1,4):
        apply(f"conversations/night_harlot{n}.txt",night)
        apply(f"conversations/PT/night_harlot{n}.txt",night_pt)
    # Informantes de P7: mantém a árvore de conversas, índices e condição da missão.
    # Muda apenas texto, em EN/ES/PT, por posição de linha validada na base.
    texts={
      1:{1:("A traveler watches the room.","Una viajera observa la sala.","Uma viajante observa o salão."),
         5:("Looking for news from the roads?","¿Buscas noticias de los caminos?","Procura notícias das estradas?"),
         7:("He never shares his plans with me.","Nunca comparte sus planes conmigo.","Ele nunca compartilha seus planos comigo.")},
      2:{1:("An informant watches the guests.","Una informante observa a los clientes.","Uma informante observa os frequentadores."),
         5:("Looking for information?","¿Buscas información?","Está procurando informações?"),
         7:("Perhaps I know something.","Quizá yo sepa algo.","Talvez eu saiba de alguma coisa."),
         8:("The traveler was talking to me.","El viajero hablaba conmigo.","O viajante estava falando comigo."),
         9:("Then tell the traveler what you know.","Entonces cuéntale lo que sabes.","Então conte ao viajante o que sabe."),
         11:("I avoid wizards. The last one brought nothing but trouble.","Evito a los magos. El último solo trajo problemas.","Evito magos. O último só trouxe problemas.")}
    }
    for n,m in texts.items():
        def conv(i,c,m=m):
            if i in m: c[2],c[3]=m[i][:2]
            return c
        def pt(i,c,m=m):
            if i in m: c[0]=m[i][2]
            return c
        apply(f"conversations/J7_6_harlot{n}.txt",conv)
        apply(f"conversations/PT/J7_6_harlot{n}.txt",pt)
    # Apenas tabelas de recipientes selecionadas, sem tabelas de inimigos.
    # Mantém todas as recompensas; 100 é o campo de chance máxima usado na base.
    seen=set()
    def loot_rows(i,c):
        if i and len(c)>4:
            t=c[0]
            if c[1] in ITEM: c[2]=ITEM[c[1]][0]
            if t in LOOT_GOLD and c[1]==LOOT_GOLD[t] and not c[4]:
                c[3]="100"; seen.add(t)
            if t=="vorator_nest" and c[1]=="1018" and not c[4]:
                c[3]="100"; seen.add(t)
        return c
    apply("rules/loot.txt",loot_rows)
    key=ROOT+"rules/loot.txt"
    missing=set(LOOT_GOLD)-seen
    assert missing=={"bandit_chest_tu","bandit_chest_or","bandit_sport_chest"},missing
    assert "vorator_nest" in seen
    # Insere cada nova linha junto à tabela existente, sem pressupor que o
    # carregador aceite IDs de tabela não contíguos.
    raw=changes[key]; text=raw[2:].decode("utf-16-le")
    result=[]; inserted=set()
    for l in text.splitlines(keepends=True):
        t=l.split("\t",1)[0]
        if t in missing and t not in inserted:
            result.append(f"{t}\t{LOOT_GOLD[t]}\tGold\t100\t\t\t\t\r\n")
            inserted.add(t)
        result.append(l)
    assert inserted==missing
    changes[key]=b"\xff\xfe"+"".join(result).encode("utf-16-le")
    return changes

def sig_file(n):
    return n.upper().startswith("META-INF/") and (n.upper().endswith((".RSA",".DSA",".EC",".SF")) or n.upper()=="META-INF/MANIFEST.MF")
def build(base,dest,changes):
    temp=dest.with_suffix(".tmp.apk")
    try:
        with zipfile.ZipFile(base) as zin, zipfile.ZipFile(temp,"w",allowZip64=True) as zout:
            for inf in zin.infolist():
                if sig_file(inf.filename): continue
                zout.writestr(inf, changes[inf.filename] if inf.filename in changes else zin.read(inf))
        with zipfile.ZipFile(base) as zin, zipfile.ZipFile(temp) as zout:
            assert zout.testzip() is None
            expected={n for n in zin.namelist() if not sig_file(n)}
            assert set(zout.namelist())==expected
            diff={n for n in expected if zin.read(n)!=zout.read(n)}
            assert diff==set(changes), diff.symmetric_difference(changes)
            for n,b in changes.items(): assert zout.read(n)==b
            assert zin.read("classes.dex")==zout.read("classes.dex")
            assert zin.read("AndroidManifest.xml")==zout.read("AndroidManifest.xml")
        os.replace(temp,dest)
    finally:
        if temp.exists(): temp.unlink()

def cert_digest(apk):
    p=subprocess.run(["apksigner","verify","--print-certs","--min-sdk-version","24",str(apk)],capture_output=True,text=True)
    if p.returncode: raise RuntimeError("apksigner verify falhou: "+p.stderr)
    d=re.findall(r"Signer #\d+ certificate SHA-256 digest:\s*([0-9a-fA-F:]+)",p.stdout)
    return [x.replace(":","").lower() for x in d]

def sign(base, unsigned, dest, args):
    if not shutil.which("apksigner"): raise RuntimeError("apksigner não encontrado")
    if cert_digest(base)!=[CERT]: raise RuntimeError("Certificado da base inesperado")
    tmp=dest.with_suffix(".tmp.apk")
    cmd=["apksigner","sign","--ks",str(args.keystore),"--ks-key-alias",args.alias,"--v1-signing-enabled","true","--v2-signing-enabled","true","--out",str(tmp)]
    if args.senha_arquivo: cmd+=["--ks-pass","file:"+str(args.senha_arquivo)]
    cmd+=[str(unsigned)]
    try:
        subprocess.run(cmd,check=True)
        if cert_digest(tmp)!=[CERT]: raise RuntimeError("Assinatura incompatível")
        os.replace(tmp,dest)
    finally:
        for p in (tmp,Path(str(tmp)+".idsig")):
            if p.exists():p.unlink()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("apk",type=Path)
    p.add_argument("--verificar",action="store_true",help="valida base e calcula alterações sem gerar APK")
    p.add_argument("--saida",type=Path,default=Path("UNCHATED_ALPHA_0_1"))
    p.add_argument("--keystore",type=Path)
    p.add_argument("--alias",default="reforgedptbr")
    p.add_argument("--senha-arquivo",type=Path)
    a=p.parse_args()
    digest=sha(a.apk)
    if digest!=BASE_SHA: p.error("APK-base não corresponde ao arquivo homologado: "+digest)
    with zipfile.ZipFile(a.apk) as z:
        if z.testzip() is not None: p.error("APK-base corrompido")
        if len(z.namelist())!=len(set(z.namelist())): p.error("Entradas duplicadas")
        changes=patch(z)
        report={"versao":"0.1-alpha","base_sha256":digest,"arquivos_alterados":sorted(changes),
                "dex_sha256":hashlib.sha256(z.read("classes.dex")).hexdigest(),
                "npc_ids_preservados":sorted(NPC),"item_ids_preservados":sorted(ITEM),
                "tabelas_loot":sorted(list(LOOT_GOLD)+["vorator_nest"]),
                "teste_fisico":"pendente","package_id":"preservado; substitui a instalação Reforged se assinado com mesma chave"}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if a.verificar:return
    a.saida.mkdir(parents=True,exist_ok=True)
    dest=a.saida/"Unchated_Lands_0_1_ALPHA_nao_assinado.apk"
    build(a.apk,dest,changes)
    report["apk_nao_assinado_sha256"]=sha(dest)
    report["validacao_zip_e_diferencas"]="OK"
    if a.keystore:
        signed=a.saida/"Unchated_Lands_0_1_ALPHA_assinado.apk"
        sign(a.apk,dest,signed,a)
        report["apk_assinado_sha256"]=sha(signed)
        report["assinatura"]="certificado idêntico, verificado"
    (a.saida/"relatorio_alpha_0_1.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    print("Concluído:",a.saida)
if __name__=="__main__": main()
