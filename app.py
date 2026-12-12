import math, random, re, streamlit as st

st.set_page_config("Научный помощник", "🔬")
ss = st.session_state
for k, v in [("plus", False), ("tip", False), ("pay", ""), ("hist", [])]: ss.setdefault(k, v)
nums = lambda s: [float(x.replace(",", ".")) for x in re.findall(r"\d+(?:[.,]\d+)?", s)]

def out(t, d, f, a):
    st.success(f"**{t}** | Дано: {d} | {f} = **{a}**")
    if not ss.plus and not ss.tip and random.random() < .25:
        ss.tip = True; st.caption("💡 Без лимитов: доп. формулы и история — в «Подписке Плюс».")

st.title("🔬 Научный помощник")
t1, t2, t3 = st.tabs(["🧮 Задачи", "📘 Шпаргалка", "👑 Подписка Плюс"])

with t1:
    q = st.text_input("Задача:", placeholder="круг 4, прямоугольник 5 и 7, скорость 120 за 2, плотность 540 и 200, 350 см в м")
    if st.button("Рассчитать", type="primary"):
        t, n = q.strip().lower(), nums(q)
        if not t: st.warning("Введите задачу.")
        elif ("круг" in t or "окружност" in t) and n and n[0] > 0:
            r = n[0]; out("Круг", f"r={r}", "S=πr², C=2πr", f"S={math.pi*r**2:.4f}, C={2*math.pi*r:.4f}")
        elif "периметр" in t and len(n) > 1 and n[0] > 0 and n[1] > 0:
            out("Периметр", f"{n[0]}, {n[1]}", "2(a+b)", 2*(n[0]+n[1]))
        elif ("площад" in t or "прямоугольник" in t) and len(n) > 1 and n[0] > 0 and n[1] > 0:
            out("Площадь", f"{n[0]}, {n[1]}", "a·b", n[0]*n[1])
        elif "скорост" in t and len(n) > 1 and n[1] > 0:
            out("Скорость", f"{n[0]}, {n[1]}", "S/t", f"{n[0]/n[1]:.4f}")
        elif "плотн" in t and len(n) > 1 and n[1] > 0:
            out("Плотность", f"{n[0]}, {n[1]}", "m/V", f"{n[0]/n[1]:.4f}")
        elif "см" in t and "в м" in t and n:
            out("Перевод", f"{n[0]} см", "/100", f"{n[0]/100} м")
        else: st.info("Проверьте условие и числа > 0.")

with t2:
    st.info("Круг: S=πr², C=2πr · Прямоугольник: S=ab, P=2(a+b) · v=S/t · ρ=m/V · 1м=100см")

with t3:
    st.subheader("Подписка «Плюс»")

    # Сюда позже подставится ссылка на оплату картой (например, тестовая ссылка Stripe)
    CHECKOUT_URL = "https://example.com/checkout"

    if ss.plus:
        st.success("«Плюс» активирован! Все функции открыты.")
    else:
        st.info("Сейчас активен обычный режим.")
        st.link_button("Купить «Плюс»", CHECKOUT_URL)

        st.write("После оплаты введи ключ подтверждения:")
        pay_key = st.text_input("Ключ оплаты", type="password", key="plus_key_input")
        valid_keys = st.secrets.get("valid_payment_keys", [])

        if st.button("Проверить оплату"):
            if pay_key.strip() in valid_keys and pay_key.strip() != "":
                ss.plus = True
                st.rerun()
            else:
                st.error("Ключ неверный или оплата ещё не прошла.")
    else:
        st.success(f"Плюс активен · {ss.pay}")
        if st.button("Отключить"): ss.plus = False; st.rerun()
        pq = st.text_input("PLUS:", placeholder="путь 60 и 3, треугольник 8 и 5, куб 4, гипотенуза 3 и 4, 72 км/ч в м/с")
        if st.button("Посчитать PLUS", type="primary"):
            pt, pn = pq.strip().lower(), nums(pq)
            if "путь" in pt and len(pn) > 1 and pn[0] > 0 and pn[1] > 0:
                a = pn[0]*pn[1]; out("Путь", f"{pn[0]}, {pn[1]}", "v·t", a); ss.hist.insert(0, f"Путь={a}")
            elif "треугольник" in pt and len(pn) > 1 and pn[0] > 0 and pn[1] > 0:
                a = .5*pn[0]*pn[1]; out("Треугольник", f"{pn[0]}, {pn[1]}", "0.5·a·h", a); ss.hist.insert(0, f"Треугольник={a}")
            elif "куб" in pt and pn and pn[0] > 0:
                a = pn[0]**3; out("Куб", f"{pn[0]}", "a³", a); ss.hist.insert(0, f"Куб={a}")
            elif ("гипотенуз" in pt or "пифагор" in pt) and len(pn) > 1 and pn[0] > 0 and pn[1] > 0:
                a = math.hypot(pn[0], pn[1]); out("Гипотенуза", f"{pn[0]}, {pn[1]}", "√(a²+b²)", f"{a:.4f}"); ss.hist.insert(0, f"Гипотенуза={a:.4f}")
            elif "км/ч" in pt and pn:
                a = pn[0]/3.6; out("км/ч→м/с", f"{pn[0]}", "/3.6", f"{a:.4f} м/с"); ss.hist.insert(0, f"{pn[0]} км/ч={a:.4f} м/с")
            else: st.info("PLUS: путь, треугольник, куб, гипотенуза, км/ч в м/с.")
        for h in ss.hist[:5]: st.caption(f"• {h}")

st.download_button("⬇️ Скачать Научного помощника", b"# Scientific Helper", "nauchnyy_pomoshnik.py", "text/x-python")
