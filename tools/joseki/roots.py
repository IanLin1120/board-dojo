"""要請 KataGo 探索的起點。S＝場上已有的棋子（黑/白），P＝已經走的手（從 T 先），R＝看哪一塊（左,下,右,上 的直線編號 1~19）"""
C4 = ('D4 Q16', 'D16 Q4')            # 四個角各佔一子，左下是黑
K34 = ('C4 Q16', 'D16 Q4'); K5 = ('C5 Q16', 'D16 Q4'); K33 = ('C3 Q16', 'D16 Q4'); K45 = ('D5 Q16', 'D16 Q4')
LB = (1, 1, 11, 11)
R = {}
def a(i, S, T, P, reg=LB, **k): R[i] = dict(S=S, T=T, P=P.split(), R=reg, **k)
# ---- 星位 ----
a('33hane', C4, 'W', 'C3 C4 D3 E3'); a('33nobi', C4, 'W', 'C3 C4 D3 E4'); a('33fei', C4, 'W', 'C3 C4 D3 F3'); a('33fei_ten', C4, 'W', 'C3 C4 D3 F3 F2 G2 E3 F4 E4 E5 D5')
a('33fei_simple', C4, 'W', 'C3 C4 D3 F3 F2 G2 E3 F4 E2'); a('33mi', C4, 'W', 'C3 C4 D3 F3 F2 G2 E3 F4 E4 E5 D5 B5 D6 E6 E7 F7'); a('33mi_tora', C4, 'W', 'C3 C4 D3 F3 F2 G2 E3 F4 E4 E5 D5 B5 D6 E6 E7 G5')
a('33fei_e4', C4, 'W', 'C3 C4 D3 F3 E4'); a('33hane2', C4, 'W', 'C3 C4 D3 E3 E2 F2'); a('33hane_t', C4, 'W', 'C3 C4 D3 E3 E2 F3')
a('k_kei', C4, 'W', 'F3 C6'); a('k_slide', C4, 'W', 'F3 C6 D2'); a('k_33', C4, 'W', 'F3 C6 C3'); a('k_jump', C4, 'W', 'F3 D6'); a('k_kick', C4, 'W', 'F3 E3 F4'); a('k_p1', C4, 'W', 'F3 H3'); a('k_p1h', C4, 'W', 'F3 H4'); a('k_p2h', C4, 'W', 'F3 J4'); a('k_p2l', C4, 'W', 'F3 J3'); a('k_att', C4, 'W', 'F3 F4')
a('dbl', C4, 'W', 'F3 T C6'); a('dbl_d6', C4, 'W', 'F3 T C6 D6'); a('dbl_f4', C4, 'W', 'F3 T C6 F4'); a('dbl_33', C4, 'W', 'F3 T C6 C3'); a('app_h', C4, 'W', 'F4'); a('app_l', C4, 'W', 'G3')
# ---- 小目 ----
a('m_low', K34, 'W', 'E3'); a('m_low_kosumi', K34, 'W', 'E3 D5'); a('m_low_p1', K34, 'W', 'E3 G3'); a('m_low_p2h', K34, 'W', 'E3 H4'); a('m_low_kick', K34, 'W', 'E3 D3'); a('m_low_e4', K34, 'W', 'E3 E4')
a('m_hi', K34, 'W', 'E4'); a('m_hi_tuke', K34, 'W', 'E4 E3 F3 D3'); a('m_hi_nadare', K34, 'W', 'E4 E3 D4 D3 C5'); a('m_hi_nadare_s', K34, 'W', 'E4 E3 D4 D3 C5 C6'); a('m_hi_nadare_b', K34, 'W', 'E4 E3 D4 D3 C5 B5'); a('m_hi_out', K34, 'W', 'E4 E5'); a('m_hi_p2h', K34, 'W', 'E4 H4'); a('m_hi_p1', K34, 'W', 'E4 G3'); a('m_hi_kei', K34, 'W', 'E4 C6'); a('m_far', K34, 'W', 'F3'); a('m_farh', K34, 'W', 'F4')
# ---- 其他古典 ----
a('taisha', K5, 'W', 'D3 E5'); a('taisha0', K5, 'W', 'D3'); a('takamoku', K45, 'W', 'C3'); a('takamoku2', K45, 'W', 'C4'); a('s33sh', K33, 'W', 'D4')
# ---- 邊上：四角黑黑白白，看下邊 ----
BB = ('D4 Q4', 'D16 Q16'); BT = (4, 1, 17, 9)
a('wari', BB, 'W', 'K3', BT); a('wari_l', BB, 'W', 'K3 G3', BT); a('wari_r', BB, 'W', 'K3 N3', BT)
a('ext2_cap', ('D4 Q4 G3', 'D16 Q16 K3 N3'), 'B', 'K5', BT); a('ext2_peep', ('D4 Q4 G3 Q7', 'D16 Q16 K3 N3 F16'), 'B', '', BT)
a('ext3_inv', ('D4 E3 C6 N3', 'D16 Q16 F3 F4 J3 Q4'), 'B', '', (3, 1, 15, 10)); a('ext3_low', ('D4 C6 Q10', 'D16 Q16 F3 K3 Q4'), 'B', 'H3', (3, 1, 14, 10)); a('ext3_low2', ('D4 C6 Q10', 'D16 Q16 F3 K3 Q4'), 'B', 'H4', (3, 1, 14, 10))
a('sh3', ('D4 Q16 C10', 'D16 Q4 K3 '), 'B', 'J4', (4, 1, 16, 10)); a('sh3b', ('D4 Q16 C10', 'D16 Q4 K3 '), 'B', 'J4 K4', (4, 1, 16, 10)); a('sh3c', ('D4 Q16 C10', 'D16 Q4 K3 '), 'B', 'J4 J3', (4, 1, 16, 10))
a('sh4', ('D4 Q16 C10', 'D16 Q4 K4 '), 'B', 'J5', (4, 1, 16, 11)); a('cap3', ('D4 Q16 C10', 'D16 Q4 K3 '), 'B', 'K5', (4, 1, 16, 11)); a('top3', ('D4 Q16 C10', 'D16 Q4 K3 '), 'B', 'K4', (4, 1, 16, 10)); a('under4', ('D4 Q16 C10', 'D16 Q4 K4 '), 'B', 'K3', (4, 1, 16, 10))
a('probe3', ('D4 Q16 C10 G3', 'D16 Q4 K3 '), 'B', 'L3', (4, 1, 16, 10)); a('gap_wide', ('D4 Q16 C6', 'D16 Q4 F3 L3 '), 'B', '', (3, 1, 15, 10)); a('hi_low', ('D4 Q16 C6', 'D16 Q4 F3 K4 '), 'B', '', (3, 1, 15, 10))
# ---- 圍空、守角、侵消 ----
a('enc_s', ('C4 E3 Q16', 'D16 Q4'), 'W', '', LB); a('enc_s_att', ('C4 E3 Q16', 'D16 Q4'), 'W', 'C3', LB); a('enc_s_sh', ('C4 E3 Q16', 'D16 Q4'), 'W', 'E4', LB); a('enc_1h', ('C4 E4 Q16', 'D16 Q4'), 'W', '', LB); a('enc_2l', ('C4 F3 Q16', 'D16 Q4'), 'W', '', LB); a('enc_2h', ('C4 F4 Q16', 'D16 Q4'), 'W', '', LB)
a('star_f3', ('D4 F3 Q16', 'D16 Q4'), 'W', 'C3', LB); a('star_f4', ('D4 F4 Q16', 'D16 Q4'), 'W', 'C3', LB); a('star_g3', ('D4 G3 Q16', 'D16 Q4'), 'W', 'C3', LB); a('star_f3_d', ('D4 F3 Q16', 'D16 Q4'), 'W', '', LB)
a('moyo2', ('D4 K4 D10 Q16', 'D16 Q4 Q10'), 'W', '', (1, 1, 14, 14)); a('moyo2_33', ('D4 K4 D10 Q16', 'D16 Q4 Q10'), 'W', 'C3', (1, 1, 14, 14)); a('moyo2_kk', ('D4 K4 D10 Q16', 'D16 Q4 Q10'), 'W', 'F3', (1, 1, 14, 14)); a('moyo2_sh', ('D4 K4 D10 Q16', 'D16 Q4 Q10'), 'W', 'J5', (1, 1, 14, 14)); a('moyo2_b', ('D4 K4 D10 Q16', 'D16 Q4 Q10'), 'B', '', (1, 1, 14, 14)); a('moyo3', ('D4 K3 C10 Q16', 'D16 Q4 Q10'), 'W', '', (1, 1, 14, 14))
# ---- 脫先 ----
a('t_app', C4, 'W', 'F3 T'); a('t_app2', C4, 'W', 'F3 T C3'); a('t_kei', C4, 'W', 'F3 C6 T'); a('t_kick', C4, 'W', 'F3 E3 F4 C6 T'); a('t_slide', C4, 'W', 'F3 C6 D2 C3 T'); a('t_33n', C4, 'W', 'C3 C4 D3 E4 T'); a('t_33n2', C4, 'W', 'C3 C4 D3 E4 E3 F4 T'); a('t_33h', C4, 'W', 'C3 C4 D3 E3 E2 F2 D2 F3 T'); a('t_kom', K34, 'W', 'E3 T'); a('t_komh', K34, 'W', 'E4 T'); a('t_tuke', K34, 'W', 'E4 E3 F3 D3 F4 C6 T'); a('t_ext2', ('D4 Q4 G3', 'D16 Q16 K3 N3'), 'B', 'Q7 T', BT); a('t_enc', ('C4 E3 Q16', 'D16 Q4'), 'W', 'C3 T', LB)

# ---- 第二輪：飛刀定石挖深一點（羋氏飛刀＝D7 外扳） ----
FD='C3 C4 D3 F3 F2 G2 E3 F4 E4 E5 D5 B5 D6 E6 B3'
a('mi0', C4, 'W', FD); a('mi', C4, 'W', FD+' D7'); a('mi_c6', C4, 'W', FD+' D7 C6 B6'); a('mi_long', C4, 'W', FD+' D7 C6 B6 C7 C8 D8 E7')
a('fd_b3', C4, 'W', 'C3 C4 D3 F3 F2 G2 E3 F4 E4 E5 D5 B5 B3'); a('fd_new', C4, 'W', 'C3 C4 D3 F3 E3 E4 F2'); a('fd_e2', C4, 'W', 'C3 C4 D3 F3 F2 G2 E2'); a('fd_f5', C4, 'W', 'C3 C4 D3 F3 F2 G2 E3 F4 E4 E5 F5')
a('nad_s', K34, 'W', 'E4 E3 D4 D3 C5 F4 C3 B4 C2'); a('nad_b', K34, 'W', 'E4 E3 D4 D3 C5 B5 B4 C3 B6'); a('nad_e', K34, 'W', 'E4 E3 D4 D3'); a('tai_d5', K5, 'W', 'D3 E5 D5'); a('tai_k', K5, 'W', 'D3 E5')
