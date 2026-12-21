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
    E(big_card([(L["hook"], 80, INK, "Black")]), 540, 370, 0.0, "pop"),
    CH("uncle", "happy", 320, 760, at(0, 0, .15), 0.7),
    CH("mum", "happy", 770, 750, at(0, 0, .35), 0.66, phase=1.2),
    E(big_card([(L["eg"], 46, INK, "Black"), (L["eg_sub"], 40, GREY, "Bold")], w=900, fill=(255, 240, 200)), 540, 1105, at(0, 0, .5), "pop"),
    E(rot(art.pill(L["no"], 72, RED, WHITE, padx=50, pady=22), -8), 540, 910, at(0, 1, .0), "pop", pulse=at(0, 1, .5)),
]))
# 1 relief is not rebate
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[4], 52), pill=L["pills"][1], els=[
    E(art.pill(L["rel"], 70, NAVY, WHITE, padx=50, pady=22), 540, 400, at(1, 0, .1), "pop"),
    CH("alex", "surprised", 300, 760, at(1, 0, .4), 0.62),
    E(big_card([(L["r1"], 44, INK, "Black"), (L["r1v"], 66, RED, "Black")], w=600), 760, 560, at(1, 1, .3), "pop", pulse=at(1, 1, .6)),
    E(big_card([(L["r2"], 44, INK, "Black"), (L["r2v"], 66, NAVY, "Black")], w=600), 760, 900, at(1, 2, .3), "pop", pulse=at(1, 2, .6)),
    E(art.icon("moneybag", 200), 230, 1180, at(1, 1, .5), "pop"),
]))
# 2 fees
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[2], 53), pill=L["pills"][2], els=[
    E(big_card([(L["fee_t"], 50, INK, "Black"), (L["fee_v"], 150, RED, "Black"), (L["fee_sub"], 44, GREY, "Bold")], w=940), 540, 440, at(2, 1, .1), "pop", pulse=at(2, 1, .7)),
    E(art.icon("moneybag", 230), 250, 1000, at(2, 0, .5), "pop"),
    CH("uncle", "worried", 760, 980, at(2, 1, .5), 0.6),
]))
# 3 lock
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[3], 54), pill=L["pills"][3], els=[
    E(art.icon("padlock", 260), 540, 360, at(3, 0, .1), "pop"),
    E(row_card("padlock", L["lock_a"], L["lock_a_sub"]), 540, 800, at(3, 1, 0), "slide_l", pulse=at(3, 1, .6)),
    E(row_card("xmark", L["lock_b"], L["lock_b_sub"]), 540, 1050, at(3, 2, 0), "slide_r", pulse=at(3, 2, .6)),
]))
# 4 returns
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[0], 55), pill=L["pills"][4], els=[
    E(big_card([(L["ret"], 62, INK, "Black")], w=940), 540, 360, at(4, 0, 0), "pop"),
    CH("dad", "worried", 340, 720, at(4, 0, .5), 0.68, phase=.5),
    E(art.icon("question", 170), 800, 660, at(4, 0, .6), "pop"),
    E(chip(L["ret_sub"], (214, 245, 228), size=46, w=960), 540, 1060, at(4, 1, .0), "slide_l"),
    E(chip(L["ret2"], (255, 226, 214), size=46, w=960), 540, 1210, at(4, 1, .5), "slide_r", pulse=at(4, 1, .8)),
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
