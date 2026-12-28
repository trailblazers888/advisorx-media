# ---------- scenes (Ep13: medical card co-payment) ----------
GREY = (90, 100, 120)
def row_card(icon_name, title, sub, w=940, fill=WHITE, isz=90):
    ic = art.icon(icon_name, isz)
    t1 = art.text_img(title, 44, INK, width=w - 220, align="left")
    t2 = art.text_img(sub, 34, GREY, width=w - 220, w="Bold", align="left")
    h = max(ic.height, t1.height + t2.height + 10) + 36
    c = art.card(w, h, fill, radius=40, outline=INK)
    c.alpha_composite(ic, (35, (h - ic.height) // 2)); y = (h - t1.height - t2.height - 10) // 2
    c.alpha_composite(t1, (180, y)); c.alpha_composite(t2, (180, y + t1.height + 10))
    return art.shadowed(c, 10, 14, 50)

S = []
# 0 hook
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[1], 51), pill=L["pills"][0], els=[
    E(big_card([(L["hook"], 62, INK, "Black")]), 540, 340, 0.0, "pop"),
    CH("mum", "happy", 300, 670, at(0, 0, .5), 0.62),
    E(art.icon("hospital", 300), 770, 700, at(0, 0, .6), "pop"),
    E(rot(art.pill(L["no"], 62, RED, WHITE, padx=44, pady=20), -6), 540, 1010, at(0, 1, .5), "pop", pulse=at(0, 1, .9)),
    E(big_card([(L["eg"], 44, INK, "Black")], w=900, fill=(255, 240, 200)), 540, 1160, at(0, 1, .2), "pop"),
]))
# 1 not decided
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[4], 52), pill=L["pills"][1], els=[
    E(big_card([(L["nd"], 72, INK, "Black"), (L["nd_sub"], 40, GREY, "Bold")], w=940), 540, 380, at(1, 0, 0), "pop", pulse=at(1, 0, .6)),
    CH("uncle", "worried", 300, 760, at(1, 0, .4), 0.62),
    E(art.icon("doc", 260), 780, 830, at(1, 1, .2), "pop"),
    E(row_card("question", L["nd2"], L["nd2_sub"]), 540, 1150, at(1, 2, 0), "slide_b"),
]))
# 2 numbers
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[2], 53), pill=L["pills"][2], els=[
    E(big_card([(L["sv_t"], 50, INK, "Black")], w=940), 540, 360, at(2, 0, 0), "pop"),
    E(bar(L["b1"], L["b1v"], 260, (255, 200, 140)), 300, 690, at(2, 1, .0), "slide_b", pulse=at(2, 1, .5)),
    E(bar(L["b2"], L["b2v"], 320, (255, 160, 140), w=440), 790, 630, at(2, 2, .0), "slide_b", pulse=at(2, 2, .5)),
    E(chip(L["cap"], (255, 240, 200), size=40, w=940), 540, 1210, at(2, 2, .6), "slide_b"),
]))
# 3 catch
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[3], 54), pill=L["pills"][3], els=[
    CH("alex", "surprised", 260, 365, at(3, 0, .1), 0.62),
    E(big_card([(L["ct_t"], 54, RED, "Black")], w=580), 750, 480, at(3, 1, .0), "pop"),
    E(row_card("xmark", L["c1"], L["c1s"]), 540, 700, at(3, 1, .1), "slide_r"),
    E(row_card("xmark", L["c2"], L["c2s"]), 540, 870, at(3, 1, .45), "slide_r"),
    E(row_card("xmark", L["c3"], L["c3s"]), 540, 1040, at(3, 1, .8), "slide_r"),
]))
# 4 exemptions
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[0], 55), pill=L["pills"][4], els=[
    E(big_card([(L["ex_t"], 52, INK, "Black")], w=940), 540, 350, at(4, 0, 0), "pop"),
    E(row_card("hospital", L["e1"], L["e1s"]), 540, 530, at(4, 0, .15), "slide_b"),
    E(row_card("heart", L["e2"], L["e2s"]), 540, 715, at(4, 0, .45), "slide_b"),
    E(row_card("shield", L["e3"], L["e3s"]), 540, 900, at(4, 0, .75), "slide_b"),
    E(row_card("check", L["e4"], L["e4s"]), 540, 1085, at(4, 1, 0), "slide_b"),
]))
# 5 CTA (dark) - Alex hosts
S.append(dict(bg=art.stars_bg(W, H, (22, 38, 62), NAVY), pill=None, dark=True, els=[
    E(art.logo_badge(True), 540, 170, 0.1, "pop"),
    E(art.text_img(L["q"], 72, WHITE, width=960), 540, 320, at(5, 0, 0), "pop"),
    E(art.icon("question", 110), 150, 640, at(5, 0, .3), "pop"),
    E(art.icon("question", 80), 940, 680, at(5, 0, .4), "pop"),
    CH("alex", "happy", 540, 540, at(5, 0, .2), 1.0),
    E(art.pill(L["cta"], 64, GOLD, NAVY, padx=56, pady=24, outline=INK), 540, 1060, at(5, 1, 0), "pop", pulse=at(5, 1, .7)),
    E(art.text_img(L["cta_sub"], 44, (255, 240, 200), width=960, w="Bold"), 540, 1230, at(5, 1, .3), "fade"),
    E(art.pill(L["follow"], 50, WHITE, NAVY, padx=46, pady=18), 540, 1560, at(5, 2, 0), "pop"),
] + [E(art.text_img(dl, 26, (170, 180, 200), width=960, w="Regular"), 540, 1700 + 38 * k, at(5, 1, .2), "fade")
     for k, dl in enumerate(L["disclaimer"].split("|"))]))
