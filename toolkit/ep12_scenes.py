# ---------- scenes (Ep12: PRS tax relief) ----------
GREY = (90, 100, 120)
def row_card(icon_name, title, sub, w=940, fill=WHITE):
    ic = art.icon(icon_name, 100)
    t1 = art.text_img(title, 46, INK, width=w - 230, align="left")
    t2 = art.text_img(sub, 36, GREY, width=w - 230, w="Bold", align="left")
    h = max(ic.height, t1.height + t2.height + 12) + 40
    c = art.card(w, h, fill, radius=40, outline=INK)
    c.alpha_composite(ic, (35, (h - ic.height) // 2)); y = (h - t1.height - t2.height - 12) // 2
    c.alpha_composite(t1, (190, y)); c.alpha_composite(t2, (190, y + t1.height + 12))
    return art.shadowed(c, 10, 14, 50)

S = []
# 0 hook
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[1], 51), pill=L["pills"][0], els=[
    E(big_card([(L["hook"], 74, INK, "Black")]), 540, 370, 0.0, "pop"),
    CH("dad", "happy", 190, 690, at(0, 0, .3), 0.56),
    CH("uncle", "happy", 540, 700, at(0, 0, .5), 0.54, phase=0.8),
    CH("mum", "happy", 890, 690, at(0, 0, .7), 0.56, phase=1.6),
    E(rot(art.pill(L["no"], 62, RED, WHITE, padx=44, pady=20), -6), 540, 975, at(0, 1, .6), "pop", pulse=at(0, 1, 1.0)),
    E(big_card([(L["eg"], 44, INK, "Black")], w=900, fill=(255, 240, 200)), 540, 1190, at(0, 1, .2), "pop"),
]))
# 1 relief is not a rebate
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[4], 52), pill=L["pills"][1], els=[
    E(big_card([(L["rb"], 66, INK, "Black"), (L["rb_sub"], 40, GREY, "Bold")], w=940), 540, 380, at(1, 1, 0), "pop", pulse=at(1, 1, .6)),
    E(art.icon("question", 190), 220, 840, at(1, 0, .3), "pop"),
    CH("uncle", "worried", 640, 780, at(1, 0, .4), 0.66),
    E(row_card("check", L["rb2"], L["rb_sub"].split(",")[0]), 540, 1130, at(1, 2, 0), "slide_b"),
]))
# 2 real saving bars
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[2], 53), pill=L["pills"][2], els=[
    E(big_card([(L["sv_t"], 52, INK, "Black")], w=940), 540, 360, at(2, 0, 0), "pop"),
    E(bar(L["b1"], L["b1v"], 480, (255, 160, 140)), 300, 610, at(2, 0, .5), "slide_b", pulse=at(2, 0, .8)),
    E(bar(L["b2"], L["b2v"], 220, (170, 215, 250)), 780, 870, at(2, 1, .2), "slide_b", pulse=at(2, 1, .6)),
]))
# 3 fees
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[3], 54), pill=L["pills"][3], els=[
    CH("alex", "surprised", 300, 365, at(3, 0, .1), 0.62),
    E(art.icon("moneybag", 260), 800, 420, at(3, 0, .3), "pop"),
    E(big_card([(L["fee_t"], 50, INK, "Black"), (L["fee_v"], 130, RED, "Black"), (L["fee_sub"], 44, GREY, "Bold")], w=940), 540, 690, at(3, 1, .1), "pop", pulse=at(3, 1, .7)),
    E(chip(L["fee2"], (255, 240, 200), size=44, w=940), 540, 1215, at(3, 1, .6), "slide_b"),
]))
# 4 locked
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[0], 55), pill=L["pills"][4], els=[
    E(art.icon("padlock", 260), 540, 400, at(4, 0, .1), "pop"),
    E(big_card([(L["lock"], 68, INK, "Black"), (L["lock_sub"], 40, GREY, "Bold")], w=940), 540, 760, at(4, 1, 0), "pop"),
    E(row_card("xmark", L["lockb"], L["lockb_sub"]), 540, 1080, at(4, 2, 0), "slide_r", pulse=at(4, 2, .6)),
]))
# 5 CTA (dark) - Alex hosts
S.append(dict(bg=art.stars_bg(W, H, (22, 38, 62), NAVY), pill=None, dark=True, els=[
    E(art.logo_badge(True), 540, 170, 0.1, "pop"),
    E(art.text_img(L["q"], 76, WHITE, width=960), 540, 320, at(5, 0, 0), "pop"),
    E(art.icon("question", 110), 150, 640, at(5, 0, .3), "pop"),
    E(art.icon("question", 80), 940, 680, at(5, 0, .4), "pop"),
    CH("alex", "happy", 540, 540, at(5, 0, .2), 1.0),
    E(art.pill(L["cta"], 64, GOLD, NAVY, padx=56, pady=24, outline=INK), 540, 1060, at(5, 1, 0), "pop", pulse=at(5, 1, .7)),
    E(art.text_img(L["cta_sub"], 44, (255, 240, 200), width=960, w="Bold"), 540, 1230, at(5, 1, .3), "fade"),
    E(art.pill(L["follow"], 50, WHITE, NAVY, padx=46, pady=18), 540, 1560, at(5, 2, 0), "pop"),
] + [E(art.text_img(dl, 26, (170, 180, 200), width=960, w="Regular"), 540, 1700 + 38 * k, at(5, 1, .2), "fade")
     for k, dl in enumerate(L["disclaimer"].split("|"))]))
