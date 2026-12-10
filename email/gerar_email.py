#!/usr/bin/env python3
"""Gera o e-mail das 7h a partir do boletim do dia.

Uso:
  python3 -I gerar_email.py boletim.json config.json saida.html

config.json: {"pagina": "https://<usuario>.github.io/<repo>/", "api": "https://script.google.com/macros/s/.../exec"}
O código de acesso vem da variável de ambiente BOLETIM_TOKEN (nunca gravar no repositório, que é público).
Também grava saida.txt (versão texto) ao lado.
"""
import datetime as dt
import html
import json
import os
import sys
import urllib.parse as up

PRI, RED, AMB, INK, MUT, LINE, SOFT = '#0a5c73', '#d62839', '#b97a00', '#10181c', '#56656c', '#dde4e7', '#f2f6f7'
FONT = "font-family:Inter,Segoe UI,Roboto,Helvetica,Arial,sans-serif"
e = lambda s: html.escape(str(s or ''), quote=True)


def url_ok(u):
    return u if isinstance(u, str) and u.startswith(('https://', 'http://')) else ''


def main():
    B = json.load(open(sys.argv[1], encoding='utf-8'))
    C = json.load(open(sys.argv[2], encoding='utf-8'))
    pagina, api, tok = C['pagina'].rstrip('/') + '/', C.get('api', ''), os.environ.get('BOLETIM_TOKEN', C.get('token', ''))
    abrir = lambda aba: f"{pagina}?k={up.quote(tok)}#{aba}" if tok else f"{pagina}#{aba}"

    def fb(it, sec, v):
        if not (api and tok):
            return abrir('artigos')
        q = {'acao': 'fb', 'k': tok, 'id': it['id'], 'v': v, 'secao': sec, 'tema': it.get('tema', ''),
             'fonte': it.get('fonte', it.get('orgao', '')), 'tipo': it.get('tipo', '')}
        return api + '?' + up.urlencode(q)

    def btn(href, txt, cor=PRI):
        return f'<a href="{e(href)}" style="display:inline-block;padding:6px 12px;margin:6px 6px 0 0;border:1px solid {LINE};border-radius:8px;color:{cor};text-decoration:none;font-size:14px">{txt}</a>'

    def bloco(titulo, corpo, aba):
        return (f'<tr><td style="padding:22px 20px 4px"><div style="font-size:20px;font-weight:700;color:{INK}">{titulo}</div></td></tr>'
                f'<tr><td style="padding:0 20px">{corpo}<div style="padding:8px 0 4px"><a href="{e(abrir(aba))}" style="color:{PRI};font-size:14px">Ver tudo em {titulo}</a></div></td></tr>')

    cor = {'r': RED, 'a': AMB}
    dest = ''.join(f'<tr><td style="padding:6px 0;font-size:15px;color:#fff"><span style="color:{ {"r":"#ff8a95","a":"#ffd166"}.get(d.get("nivel"),"#8fe0f5") }">&#9679;</span>&nbsp; <b>{e(d["titulo"])}</b> {e(d["texto"])}</td></tr>' for d in B['destaques'])

    arts = sorted([a for a in B['artigos'] if a.get('dia')], key=lambda a: -a.get('relevancia', 0))[:3]
    art_html = ''.join(
        f'<div style="border-top:1px solid {LINE};padding:12px 0">'
        f'<div style="font-size:13px;color:{MUT}">{e(a["tema"])} · {e(a["fonte"])} · {e(a["tipo"])}{" · <b style=color:"+AMB+">não revisado por pares</b>" if a.get("preprint") else ""}</div>'
        f'<div style="font-size:16px;font-weight:600;color:{INK};margin:4px 0">{e(a["titulo"])}</div>'
        f'<div style="font-size:15px;color:{INK}">{e(a["resumo"])}</div>'
        + (f'<a href="{e(url_ok(a.get("url")))}" style="color:{PRI};font-size:14px">Abrir artigo</a><br>' if url_ok(a.get('url')) else '')
        + btn(fb(a, 'artigo', 1), '&#128077; Útil') + btn(fb(a, 'artigo', -1), '&#128078; Não útil', MUT) + '</div>' for a in arts)
    extra = len([a for a in B['artigos'] if a.get('dia')]) - len(arts)
    if extra > 0:
        art_html += f'<div style="font-size:14px;color:{MUT}">Mais {extra} na página, com filtro por tema.</div>'

    dir_html = ''.join(f'<div style="border-top:1px solid {LINE};padding:10px 0;font-size:15px"><b style="color:{ {"red":RED,"amb":AMB}.get(d.get("classe"),PRI) }">{e(d["status"])}</b> · {e(d["orgao"])} · {e(d["data"])}<br><span style="color:{INK}">{e(d["titulo"])}</span><br><span style="font-size:13px;color:{MUT}">Impacto: {e(d["impacto"])}</span></div>' for d in B['diretrizes'][:3]) or f'<div style="color:{MUT};font-size:15px">Nada novo.</div>'

    P = B.get('painel') or {}
    painel = (f'<div style="font-size:16px;font-weight:600;color:{INK}">{e(P.get("titulo"))}</div>'
              + ''.join(f'<div style="font-size:14px;padding:3px 0;color:{INK}"><b>{e(c["nome"])}</b>: {e(c["valor"])} {e(c["unidade"])} · <span style="color:{ {"red":RED,"amb":AMB}.get(c.get("classe"),"#2f7d4f") }">{e(c["nivel"])}</span></div>' for c in P.get('cards', [])))

    sur = ''.join(f'<div style="border-top:1px solid {LINE};padding:10px 0;font-size:15px"><b style="color:{ {"red":RED,"amb":AMB}.get(s.get("classe"),"#2f7d4f") }">Risco {e(str(s["risco"]).lower())}</b> · {e(s["titulo"])}<br><span style="font-size:13px;color:{MUT}">{e(s["motivo"])}</span></div>' for s in B['surtos'][:3])

    aviso = f'<tr><td style="padding:10px 20px;background:#fff4d6;font-size:14px;color:{INK}">Boletim de exemplo para teste: o conteúdo não é real.</td></tr>' if B.get('exemplo') else ''
    if B.get('nota'):
        aviso += f'<tr><td style="padding:14px 20px;background:{SOFT};font-size:15px;color:{INK}">{e(B["nota"])}</td></tr>'
    out = f'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Boletim Infecto</title></head>
<body style="margin:0;background:{SOFT};{FONT}">
<div style="display:none;max-height:0;overflow:hidden">{e(" ".join(d["titulo"]+" "+d["texto"] for d in B["destaques"][:2]))}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{SOFT}"><tr><td align="center" style="padding:12px 8px">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="max-width:600px;background:#ffffff;border-radius:12px;overflow:hidden;{FONT}">
<tr><td style="background:{PRI};padding:22px 20px">
<div style="font-size:30px;font-weight:700;color:#fff">Boletim Infecto</div>
<div style="font-size:14px;color:#d6eef4;margin:4px 0 12px">{e(B["dataExtenso"])} · SE {e(B.get("se"))} · Bom dia, Bárbara</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0">{dest}</table>
<div style="padding-top:14px"><a href="{e(abrir('artigos'))}" style="display:inline-block;background:#fff;color:{PRI};font-weight:700;padding:12px 18px;border-radius:8px;text-decoration:none;font-size:15px">Abrir boletim completo</a></div>
</td></tr>{aviso}
{bloco('Artigos', art_html, 'artigos')}
{bloco('Diretrizes', dir_html, 'diretrizes')}
{bloco('Painel SP', painel, 'painel')}
{bloco('Surtos', sur, 'surtos')}
<tr><td style="padding:22px 20px;font-size:13px;color:{MUT};border-top:1px solid {LINE}">
Fontes: Nature, NEJM, Lancet, CID, JAMA, CMI, IDSA, CDC, ESCMID, SHEA, ASM, SBI, Ministério da Saúde, COVISA, ANVISA, Cochrane, UpToDate e PubMed; dados do Painel SP: InfoDengue e InfoGripe. Confira sempre a fonte original.<br>
<a href="{e(abrir('preferencias'))}" style="color:{PRI}">Ajustar temas ou mandar sugestão</a> · <a href="{e(abrir('guia'))}" style="color:{PRI}">Guia de bolso CCIH</a></td></tr>
</table></td></tr></table></body></html>'''
    open(sys.argv[3], 'w', encoding='utf-8').write(out)

    txt = [f'Boletim Infecto · {B["dataExtenso"]}', ''] + [f'- {d["titulo"]} {d["texto"]}' for d in B['destaques']]
    txt += ['', 'Artigos:'] + [f'- {a["titulo"]} ({a["fonte"]})' for a in arts]
    txt += ['', f'Boletim completo: {abrir("artigos")}']
    open(sys.argv[3].rsplit('.', 1)[0] + '.txt', 'w', encoding='utf-8').write('\n'.join(txt))


if __name__ == '__main__':
    main()
