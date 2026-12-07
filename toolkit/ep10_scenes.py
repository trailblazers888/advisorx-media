# ---------- scenes (Ep10: MediAsas, what you still pay) ----------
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
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[1], 31), pill=L["pills"][0], els=[
    E(big_card([(L["hook"], 70, INK, "Black")]), 540, 350, 0.0, "pop"),
    CH("alex", "surprised", 330, 760, at(0, 0, .15), 0.76),
    CH("mum", "worried", 790, 810, at(0, 0, .35), 0.66, phase=1.2),
    E(art.icon("question", 120), 950, 650, at(0, 1, .2), "pop"),
    E(big_card([(L["launch"], 44, INK, "Black"), (L["from"], 40, GREY, "Bold")], w=900, fill=(255, 240, 200)), 540, 1110, at(0, 0, .3), "pop", pulse=at(0, 1, .5)),
]))
# 1 deductible
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[4], 32), pill=L["pills"][1], els=[
    E(big_card([(L["ded"], 56, INK, "Black"), (L["ded_v"], 170, RED, "Black"), (L["ded_sub"], 44, GREY, "Bold")]), 540, 325, at(1, 0, 0), "pop"),
    E(art.icon("hospital", 240), 230, 950, at(1, 0, .3), "pop"),
    CH("dad", "worried", 750, 935, at(1, 0, .4), 0.55),
    E(art.pill(L["older"], 48, GOLD, NAVY, padx=40, pady=20), 540, 1210, at(1, 1, 0), "pop", pulse=at(1, 1, .6)),
]))
# 2 non-panel
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[2], 33), pill=L["pills"][2], els=[
    E(big_card([(L["np"], 56, INK, "Black"), (L["np_v"], 170, RED, "Black"), (L["np_sub"], 44, GREY, "Bold")]), 540, 325, at(2, 0, 0), "pop"),
    CH("alex", "worried", 360, 930, at(2, 0, .2), 0.55),
    E(art.icon("moneybag", 230), 800, 945, at(2, 0, .45), "pop"),
    E(chip(L["np_chip"], (255, 240, 200), size=44, w=900), 540, 1195, at(2, 0, .65), "slide_b"),
]))
# 3 waiting periods
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[3], 34), pill=L["pills"][3], els=[
    E(rot(art.pill(L["wait"], 52, RED, WHITE, padx=46, pady=20), -3), 540, 350, at(3, 0, 0), "pop", pulse=at(3, 0, .6)),
    CH("alex", "surprised", 540, 565, at(3, 0, .2), 0.7),
    E(big_card([(L["d30"], 84, NAVY, "Black"), (L["d30_sub"], 38, GREY, "Bold")], w=470), 290, 975, at(3, 1, .2), "slide_l"),
    E(big_card([(L["d120"], 84, RED, "Black"), (L["d120_sub"], 38, GREY, "Bold")], w=470), 790, 975, at(3, 1, .6), "slide_r"),
]))
# 4 fine print
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[0], 35), pill=L["pills"][4], els=[
    CH("uncle", "worried", 360, 360, at(4, 0, 0), 0.78, phase=.5),
    E(art.icon("doc", 200), 790, 450, at(4, 0, .2), "pop"),
    E(row_card("xmark", L["pre"], L["pre_sub"]), 540, 770, at(4, 0, .3), "slide_l"),
    E(row_card("uparrow", L["prem"], L["prem_sub"]), 540, 975, at(4, 1, 0), "slide_r", pulse=at(4, 1, .6)),
    E(chip(L["final"], (255, 240, 200), size=40, w=940), 540, 1190, at(4, 1, .4), "slide_b"),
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
