#!/usr/bin/env python3
"""Alpha 0.3: integração ENB local e adaptação temática, cumulativa."""
import argparse, json, zipfile
from pathlib import Path
import Atualizar_UNCHATED_ALPHA_0_1 as a1
import Atualizar_UNCHATED_ALPHA_0_2 as a2
ROOT='assets/data/'
ITEMS={
 '10112':('War Batons','Bastones de guerra','Боевые дубинки','Bastões de Guerra','A pair of hardwood batons used in combat.','Un par de bastones de madera dura usados en combate.','Пара боевых дубинок из твёрдого дерева.','Um par de bastões de madeira resistente usados em combate.'),
 '10113':('Wanderer Leather Jacket','Chaqueta del viajero','Куртка странника','Jaqueta do Andarilho','A sturdy leather jacket worn by wandering warriors.','Una chaqueta resistente de los guerreros errantes.','Прочная кожаная куртка странствующих воинов.','Jaqueta de couro resistente usada por guerreiros errantes.'),
 '10114':('Cane Spirit','Aguardiente de caña','Тростниковый дистиллят','Aguardente de Cana','Strong homemade spirit. Costs 50 HP; +3 melee damage for 40 seconds.','Aguardiente casero fuerte. Pierde 50 PV; +3 al daño cuerpo a cuerpo durante 40 segundos.','Крепкий домашний напиток. -50 ОЗ; +3 к урону в ближнем бою на 40 секунд.','Destilado caseiro forte. Reduz 50 PV e concede +3 de ataque corpo a corpo por 40 segundos.'),
 '10115':('Alchemical Spirit','Alcohol alquímico','Алхимический спирт','Destilado Alquímico','Costs 105 HP; +100 melee damage for 3 seconds.','Pierde 105 PV; +100 al daño cuerpo a cuerpo durante 3 segundos.','-105 ОЗ; +100 к урону в ближнем бою на 3 секунды.','Reduz 105 PV e concede +100 de ataque corpo a corpo por 3 segundos.')}
NPC={'metalist_female','metalist_female_2'}
def cultural(z,changes):
    counts={}
    def apply(path,fn):
        n=ROOT+path; raw=changes.get(n,z.read(n)); count=0
        def wrapper(i,c):
            nonlocal count
            before=c[:]; out=fn(i,c)
            if out!=before:count+=1
            return out
        updated=a1.rows(raw,wrapper)
        if updated!=raw:changes[n]=updated
        counts[path]=count
    def names(i,c):
        if i and c[0] in NPC:c[1:5]=['Crypt Zealot','Fanática de la cripta','Фанатичка склепа','Fanática da Cripta']
        return c
    def npc(i,c):
        if i and c[0] in NPC:
            a2.require(c[11]=='female_slave;composite/female_mainhand_rod' and c[20]=='metal','NPC divergente')
            c[11]='female_tunic_white;composite/female_mainhand_rod';c[20]='hey2'
        return c
    def item(i,c):
        if i and c[0] in ITEMS:c[1]=ITEMS[c[0]][0]
        return c
    def desc(i,c):
        if i and c[0] in ITEMS:
            v=ITEMS[c[0]];c[1:9]=[v[0],v[4],v[1],v[5],v[2],v[6],v[3],v[7]]
            for j in range(9,len(c)-1,2):c[j:j+2]=[v[0],v[4]]
        return c
    def weapon(i,c):
        if i and c[0] in ('drumsticks','drumsticks_2'):c[1]='War Batons'
        return c
    def loot(i,c):
        if i and len(c)>2 and c[1] in ITEMS:c[2]=ITEMS[c[1]][0]
        return c
    for path,fn in [('rules/bestiary_names.txt',names),('rules/bestiary.txt',npc),('rules/items.txt',item),('rules/items_text.txt',desc),('rules/weapons.txt',weapon),('rules/loot.txt',loot)]:apply(path,fn)
    a2.require([counts[k] for k in ('rules/bestiary_names.txt','rules/bestiary.txt','rules/items.txt','rules/items_text.txt','rules/weapons.txt')]==[2,2,4,4,2],'Contagem cultural divergente')
    for n in ('sprites/female_tunic_white.png','sprites/composite/female_mainhand_rod.png','sounds/hey2.mp3'):a2.require(ROOT+n in z.namelist(),'Recurso ausente '+n)
    return counts

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('apk',type=Path);p.add_argument('--enb',type=Path,required=True);p.add_argument('--arte',type=Path,default=Path(__file__).resolve().parent/'arte');p.add_argument('--saida',type=Path,default=Path('UNCHATED_ALPHA_0_3'));p.add_argument('--verificar',action='store_true');p.add_argument('--keystore',type=Path);p.add_argument('--alias',default='reforgedptbr');p.add_argument('--senha-arquivo',type=Path);a=p.parse_args()
    changes,report=a2.prepare(a.apk,a.arte,a.enb)
    with zipfile.ZipFile(a.apk) as z:report['cultural']=cultural(z,changes)
    report.update(version='0.3-alpha',modified_files=sorted(changes));print('Arquivos:',len(changes),'ENB:',len(report['enb_imports']),'Cultural:',report['cultural'])
    if a.verificar:return
    a.saida.mkdir(parents=True,exist_ok=True);dest=a.saida/'Unchated_Lands_0_3_ALPHA_nao_assinado.apk';a1.build(a.apk,dest,changes);a2.verify(a.apk,dest,changes);report['unsigned_sha256']=a1.sha(dest);report['static_validation']='OK'
    if a.keystore:
        signed=a.saida/'Unchated_Lands_0_3_ALPHA_assinado.apk';a1.sign(a.apk,dest,signed,a);a2.verify(a.apk,signed,changes);report['signed_sha256']=a1.sha(signed)
    (a.saida/'relatorio_alpha_0_3.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8');print('Concluído:',a.saida)
if __name__=='__main__':main()
