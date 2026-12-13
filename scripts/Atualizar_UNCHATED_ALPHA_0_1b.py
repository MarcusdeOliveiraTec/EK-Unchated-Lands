#!/usr/bin/env python3
"""Alpha 0.1b: identidade visual + alterações de dados da 0.1.
Python 3.9+, sem Pillow no dispositivo. Artes PNG fornecidas separadamente.
"""
import argparse
import hashlib
import json
import struct
import zipfile
from pathlib import Path
import Atualizar_UNCHATED_ALPHA_0_1 as alpha

ART = {
    'assets/data/ui/logo.png': ('logo.png', (1673,530), '2d3912d45562f372ff54c1050b29930995cb3b2c27a91fcec738eb948dd9f82f'),
    'assets/data/ui/logo2.png': ('logo2.png', (550,162), 'e0264b3f06b15651a52f4820be53e70a2c3b67919b7ca9989a6ff6b00ea3c1cd'),
    'assets/data/ui/logo3.png': ('logo3.png', (1295,408), '2789c7958849ab178eb8ba34b8dbeab944cc462065b81e3f2b3a8f14266c361d'),
    'res/drawable-xhdpi/icon.png': ('icon.png', (96,96), '1f781d29e3f72027afe601631e99bcb1f99092ac69e19cd6d31ad425953ca864'),
}

def png_size(b):
    if b[:8] != b'\x89PNG\r\n\x1a\n' or b[12:16] != b'IHDR':
        raise ValueError('PNG inválido')
    return struct.unpack('>II',b[16:24])

def verify_output(base, output, changes):
    with zipfile.ZipFile(base) as x, zipfile.ZipFile(output) as y:
        assert y.testzip() is None
        expected = {n for n in x.namelist() if not alpha.sig_file(n)}
        actual = {n for n in y.namelist() if not alpha.sig_file(n)}
        assert expected == actual
        assert len(y.namelist()) == len(set(y.namelist()))
        assert {n for n in expected if x.read(n) != y.read(n)} == set(changes)
        for n, b in changes.items(): assert y.read(n) == b
        for n in ['classes.dex','AndroidManifest.xml','resources.arsc'] + [f'assets/data/ui/splash{i}.png' for i in range(1,4)]:
            assert x.read(n) == y.read(n), n
        for n, (_, size, digest) in ART.items():
            b = y.read(n)
            assert png_size(b) == size and hashlib.sha256(b).hexdigest() == digest

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('apk',type=Path,help='REV10.4 assinada original, não a Alpha anterior')
    p.add_argument('--arte',type=Path,default=Path(__file__).resolve().parent/'arte')
    p.add_argument('--saida',type=Path,default=Path('UNCHATED_ALPHA_0_1b'))
    p.add_argument('--verificar',action='store_true')
    p.add_argument('--keystore',type=Path)
    p.add_argument('--alias',default='reforgedptbr')
    p.add_argument('--senha-arquivo',type=Path)
    a = p.parse_args()
    if alpha.sha(a.apk) != alpha.BASE_SHA: p.error('APK-base diferente da REV10.4 verificada')
    with zipfile.ZipFile(a.apk) as z:
        if z.testzip() is not None: p.error('APK-base corrompido')
        if len(z.namelist()) != len(set(z.namelist())): p.error('Entradas duplicadas')
        changes = alpha.patch(z)
        assert len(changes) == 19
        for n,(name,size,digest) in ART.items():
            b=(a.arte/name).read_bytes()
            if hashlib.sha256(b).hexdigest()!=digest or png_size(b)!=size or png_size(z.read(n))!=size:
                p.error('Arte incompatível: '+name)
            changes[n]=b
        assert len(changes)==23
        report={'versao':'0.1b-alpha','base_sha256':alpha.BASE_SHA,'arquivos_alterados':sorted(changes),'artes':{n:{'dimensoes':size,'sha256':digest} for n,(_,size,digest) in ART.items()},'dex_sha256':hashlib.sha256(z.read('classes.dex')).hexdigest(),'teste_fisico':'pendente','package_id':'preservado; substitui Reforged com mesma assinatura'}
    print(json.dumps(report,ensure_ascii=False,indent=2))
    if a.verificar: return
    a.saida.mkdir(parents=True,exist_ok=True)
    dest=a.saida/'Unchated_Lands_0_1b_ALPHA_nao_assinado.apk'
    alpha.build(a.apk,dest,changes)
    verify_output(a.apk,dest,changes)
    report['apk_nao_assinado_sha256']=alpha.sha(dest)
    report['validacao']='CRC, alterações exatas, PNGs, DEX, manifesto, resources.arsc e 3 splashes: OK'
    if a.keystore:
        signed=a.saida/'Unchated_Lands_0_1b_ALPHA_assinado.apk'
        alpha.sign(a.apk,dest,signed,a)
        verify_output(a.apk,signed,changes)
        report['apk_assinado_sha256']=alpha.sha(signed)
        report['assinatura']='certificado compatível verificado pelo apksigner'
    (a.saida/'relatorio_alpha_0_1b.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Concluído:',a.saida)
if __name__=='__main__': main()
