# ---------- scenes (Ep09: EPF Q3 income) ----------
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
    E(big_card([(L["hook"], 70, INK, "Black")]), 540, 350, at(0, 0, 0), "pop"),
    CH("alex", "surprised", 330, 630, at(0, 0, .15), 0.9),
    CH("mum", "worried", 790, 700, at(0, 0, .35), 0.75, phase=1.2),
    E(art.icon("question", 120), 990, 690, at(0, 0, .6), "pop"),
    E(rot(chip(L["group"] + ": " + L["chat"], (200, 245, 205), size=42, w=820), -3), 540, 1110, at(0, 1, 0), "pop", pulse=at(0, 1, .5)),
]))
# 1 the headline: Q2 vs Q3 (Q2 value not stated in the article, so no number on it)
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[4], 32), pill=L["pills"][1], els=[
    E(bar(L["q2"], L["q2v"], 460, (180, 190, 210), w=380), 320, 1060 - 560, at(1, 1, 0), "slide_b"),
    E(bar(L["q3"], L["q3v"], 340, (255, 190, 90), w=380), 760, 1060 - 440, at(1, 0, 0), "slide_b"),
    E(art.pill(L["gap"], 52, RED, WHITE, padx=44, pady=20), 540, 1140, at(1, 1, .35), "pop", pulse=at(1, 1, .8)),
    E(art.text_img(L["star"], 34, INK, width=800, w="Bold"), 540, 1290, at(1, 1, .5), "fade"),
]))
# 2 full picture
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[2], 33), pill=L["pills"][2], els=[
    E(bar(L["y25"], L["y25v"], 270, (180, 190, 210), w=360), 300, 920 - 370, at(2, 0, 0), "slide_b"),
    E(bar(L["y26"], L["y26v"], 360, (130, 200, 150), w=360), 740, 920 - 460, at(2, 0, .2), "slide_b"),
    E(rot(art.pill(L["up"], 70, GOLD, NAVY, padx=36, pady=14), -8), 260, 365, at(2, 0, .6), "pop"),
    E(row_card("doc", L["once"], L["once_sub"]), 540, 990, at(2, 1, 0), "slide_b", pulse=at(2, 1, .6)),
]))
# 3 the catch
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[3], 34), pill=L["pills"][3], els=[
    E(rot(art.pill(L["catch"], 64, RED, WHITE, padx=46, pady=20), -4), 540, 325, at(3, 0, 0), "pop", pulse=at(3, 0, .6)),
    CH("alex", "worried", 540, 520, at(3, 0, .2), 0.54, anim="slide_b"),
    E(art.icon("moneybag", 160), 180, 580, at(3, 0, .5), "pop"),
    E(art.icon("sparkle", 100), 890, 580, at(3, 0, .6), "pop"),
    E(chip(L["time"], (255, 240, 200), size=48, w=940), 540, 815, at(3, 1, 0), "pop"),
    E(row_card("check", L["early"], L["early_sub"]), 540, 910, at(3, 1, .35), "slide_l"),
    E(row_card("question", L["late"], L["late_sub"]), 540, 1085, at(3, 1, .65), "slide_r"),
]))
# 4 cost of waiting
S.append(dict(bg=art.pastel_bg(W, H, PASTEL[0], 35), pill=L["pills"][4], els=[
    E(chip(L["wait"], WHITE, size=52, w=860), 540, 360, at(4, 0, 0), "pop"),
    CH("dad", "worried", 330, 545, at(4, 0, .15), 0.9, phase=.5),
    E(art.icon("padlock", 150), 800, 580, at(4, 0, .35), "pop"),
    E(art.icon("xmark", 110), 880, 740, at(4, 0, .5), "pop"),
    E(art.pill(L["less"], 66, RED, WHITE, padx=50, pady=22), 540, 1020, at(4, 0, .6), "pop", pulse=at(4, 0, .9)),
    E(chip(L["nopromise"], (255, 240, 200), size=40, w=940), 540, 1165, at(4, 1, 0), "slide_b"),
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
