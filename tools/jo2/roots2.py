"""邊上：立一拆二、立二拆三、立三拆四，被打入時怎麼應"""
R = {}; SD = (3, 1, 15, 10)
def a(i, S, T, P, reg=SD, **k): R[i] = dict(S=S, T=T, P=P.split(), R=reg, **k)
E12 = ('D4 C6 Q16', 'D16 Q4 F3 J3'); E23 = ('D4 E3 C6 Q16', 'D16 Q4 F3 F4 K3'); E34 = ('D4 E3 E4 C6 Q16', 'D16 Q4 F3 F4 F5 L3'); E24 = ('D4 E3 C6 Q16', 'D16 Q4 F3 F4 L3'); E13 = ('D4 C6 Q16', 'D16 Q4 F3 K3')
E23S = ('D4 E3 C6 Q16 N3', 'D16 Q4 F3 F4 K3 R9')
for n, S, M in (('e12', E12, ['', 'H3', 'G3', 'G4', 'H5']), ('e23', E23, ['', 'H3', 'G3', 'H4', 'J3']), ('e23s', E23S, ['', 'H3', 'J3', 'H4']), ('e34', E34, ['', 'H3', 'J3', 'J4']), ('e24', E24, ['', 'H3', 'J3', 'J4']), ('e13', E13, ['', 'H3', 'H4', 'G3'])):
    for m in M: a(n + ('_' + m if m else ''), S, 'B', m)
if __import__('os').environ.get('R3', '1') == '1':
    LB = (1, 1, 11, 11); C4 = ('D4 Q16', 'D16 Q4'); K34 = ('C4 Q16', 'D16 Q4'); K45 = ('D5 Q16', 'D16 Q4')
    for n, S, M in (('p1_33', C4, 'F3 H3 C3'), ('kick_k3', C4, 'F3 E3 F4 C6 K3'), ('nobi_e3', C4, 'C3 C4 D3 E4 E3 F4'), ('old33', C4, 'C3 C4 D3 E3 E2 F2 D2 F3'), ('kkei_j3', C4, 'F3 C6 D2 C3 J3'), ('tuke_k4', K34, 'E4 E3 F3 D3 F4 C6 K4'), ('kos_j3', K34, 'E3 D5 J3'), ('taka_c4', K45, 'C4 C5 D4'), ('p2_c6', C4, 'F3 J3 C6'), ('p1_c6', C4, 'F3 H3 C6')): a(n, S, 'W', M, LB)
