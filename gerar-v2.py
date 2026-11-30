"""Gera v2.html (paleta azul + preto) a partir do index.html (paleta azul-marinho + dourado).
Edite sempre o index.html e rode:  python gerar-v2.py
"""
import pathlib

AQUI = pathlib.Path(__file__).parent
TROCAS = [
    ('--bg:#F5F2EB;--paper:#FDFCF9;--sand:#ECE6D9;--line:#E2DAC9;', '--bg:#F4F4F5;--paper:#FFFFFF;--sand:#F2F0EE;--line:#E6E3E1;'),
    ('--ink:#0F1B2D;--ink2:#36435A;--muted:#5A6577;', '--ink:#161616;--ink2:#3D3D42;--muted:#6B6B72;'),
    ('--night:#0A1220;--night2:#131E30;--nline:#2C3A50;', '--night:#0B0B0C;--night2:#1A1A1C;--nline:#2E2E33;'),
    ('--gold:#B38A42;--gold2:#E2C07C;--goldd:#83632A;', '--gold:#0094E3;--gold2:#4DB8F0;--goldd:#0072B0;'),
    ('--green:#14834A;--green2:#0F6B3C;--red:#C2362B;', '--green:#22A050;--green2:#1B8641;--red:#E5383B;'),
    ('#B38A42', '#0094E3'), ('#E2C07C', '#4DB8F0'), ('#0F1B2D', '#161616'), ('#14834A', '#22A050'),
    ('rgba(226,192,124', 'rgba(77,184,240'), ('rgba(224,190,120,.42)', 'rgba(77,184,240,.30)'),
    ('rgba(15,27,45', 'rgba(22,22,22'), ('rgba(20,131,74', 'rgba(34,160,80'), ('rgba(131,99,42', 'rgba(0,114,176'), ('rgba(194,54,43', 'rgba(229,56,59'),
    ('#EDE9DE', '#EFEFF0'), ('#2A3647', '#2E2E33'), ('#C9CFD8', '#CFCFD4'), ('#AEB6C2', '#B4B4BA'), ('#D6DAE0', '#DADADE'),
    ('#1E2a3a', '#222226'), ('#EAF5EE', '#E8F6ED'), ('#F2F8F4', '#EEF7FD'),
    ('<title>Mini curso Novo Lucro Presumido</title>', '<title>Novo Lucro Presumido v2</title>'),
]
t = (AQUI / 'index.html').read_text(encoding='utf-8')
for a, b in TROCAS:
    t = t.replace(a, b)
(AQUI / 'v2.html').write_text(t, encoding='utf-8')
print('v2.html gerado')
