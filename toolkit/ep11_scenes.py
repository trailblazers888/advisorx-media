# ---------- scenes (Ep11: home loan rejected) ----------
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
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[1], 41), pill=L["pills"][0], els=[
    E(big_card([(L["hook"], 74, INK, "Black")]), 540, 370, 0.0, "pop"),
    CH("dad", "worried", 320, 730, at(0, 0, .15), 0.7),
    CH("mum", "worried", 770, 750, at(0, 0, .35), 0.66, phase=1.2),
    E(big_card([(L["eg"], 44, INK, "Black"), (L["eg_sub"], 40, GREY, "Bold")], w=900, fill=(255, 240, 200)), 540, 1105, at(0, 0, .5), "pop"),
    E(rot(art.pill(L["no"], 72, RED, WHITE, padx=50, pady=22), -8), 540, 910, at(0, 1, .2), "pop", pulse=at(0, 1, .7)),
]))
# 1 rates
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[4], 42), pill=L["pills"][1], els=[
    E(big_card([(L["rate_t"], 50, INK, "Black"), (L["rate_v"], 140, RED, "Black"), (L["rate_sub"], 42, GREY, "Bold")], w=940), 540, 440, at(1, 0, .1), "pop", pulse=at(1, 0, .75)),
    E(art.icon("doc", 230), 230, 940, at(1, 0, .4), "pop"),
    CH("uncle", "worried", 750, 930, at(1, 0, .5), 0.6),
    E(chip(L["range"], (255, 240, 200), size=46, w=960), 540, 1210, at(1, 1, 0), "slide_b"),
]))
# 2 unused card
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[2], 43), pill=L["pills"][2], els=[
    CH("alex", "surprised", 540, 420, at(2, 0, .1), 0.74),
    E(row_card("xmark", L["card"], L["card_sub"]), 540, 815, at(2, 1, 0), "slide_l", pulse=at(2, 1, .7)),
    E(big_card([(L["dsr"], 46, NAVY, "Black"), (L["dsr_sub"], 38, GREY, "Bold")], w=940), 540, 1045, at(2, 1, .5), "slide_b"),
]))
# 3 guarantor
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[3], 44), pill=L["pills"][3], els=[
    E(big_card([(L["gua"], 62, INK, "Black"), (L["gua_sub"], 42, GREY, "Bold")]), 540, 400, at(3, 0, 0), "pop"),
    CH("mum", "worried", 330, 790, at(3, 0, .3), 0.66),
    E(art.icon("doc", 240), 790, 790, at(3, 0, .5), "pop"),
    E(chip(L["gua2"], (255, 240, 200), size=46, w=940), 540, 1070, at(3, 1, 0), "slide_b"),
    E(art.pill(L["power"] + " \u2193", 50, RED, WHITE, padx=44, pady=20), 540, 1215, at(3, 1, .4), "pop", pulse=at(3, 1, .8)),
]))
# 4 another bank
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[0], 45), pill=L["pills"][4], els=[
    E(big_card([(L["try"], 62, INK, "Black")], w=940), 540, 360, at(4, 0, 0), "pop"),
    CH("uncle", "happy", 360, 700, at(4, 0, .2), 0.7, phase=.5),
    E(art.icon("question", 170), 800, 640, at(4, 0, .4), "pop"),
    E(row_card("uparrow", L["flag"], L["flag_sub"]), 540, 1020, at(4, 1, .2), "slide_r", pulse=at(4, 1, .7)),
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
