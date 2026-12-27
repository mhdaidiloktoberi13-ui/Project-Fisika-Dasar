import tkinter as tk
import math
import random

root = tk.Tk()
root.title("Simulasi Fisika Fluida - 7 Menu, 6 Simulasi & Penjelasan Rumus")
root.geometry("880x590")
root.resizable(False, False)
root.configure(bg="#1E272E")

mode = tk.IntVar(value=6)
t, pts, bg_pts, y_pos, h_air = 0.0, list(), list(), 0.0, None
val_a, val_b = 50.0, 1000.0

top = tk.Frame(root, bg="#161D23", pady=8)
top.pack(fill="x")

def ganti_mode():
    global pts, bg_pts, y_pos, h_air
    pts, bg_pts, y_pos, h_air = list(), list(), 0.0, None
    m = mode.get()
    if m == 7:
        root.destroy()
        return
    cfg = {
        1: ("Tinggi Air H (m):", "10", "Kedalaman Lubang h (m):", "4"),
        2: ("Massa Benda (kg):", "40", "Volume Benda (m³):", "0.06"),
        3: ("Gaya Tekan F1 (N):", "400", "Massa Mobil (kg):", "800"),
        4: ("Kecepatan Awal v1 (m/s):", "2", "Rasio Penyempitan (2-5):", "3"),
        5: ("Kecepatan Udara (m/s):", "80", "Massa Pesawat (kg):", "4000"),
        6: ("Kecepatan Udara v (m/s):", "50", "Massa Jenis Cairan (kg/m³):", "1000")
    }
    la, da, lb, db = cfg.get(m)
    lbl1.config(text=la); lbl2.config(text=lb)
    ent1.delete(0, tk.END); ent1.insert(0, da)
    ent2.delete(0, tk.END); ent2.insert(0, db)
    if m == 2: y_pos = 150.0
    proses_input()

menus = ((1,"1. Torricelli"), (2,"2. Archimedes"), (3,"3. Pascal"),
         (4,"4. Venturi"), (5,"5. Sayap Pesawat"), (6,"6. Tabung Pitot"), (7,"7. Keluar"))
for i, nama in menus:
    tk.Radiobutton(top, text=nama, variable=mode, value=i, indicatoron=0, bg="#2F3640", fg="white",
                   selectcolor="#D63031" if i == 7 else "#00D8D6", font=("Segoe UI", 8, "bold"),
                   padx=8, pady=6, command=ganti_mode).pack(side="left", padx=4)
panel = tk.Frame(root, bg="#2F3640", pady=10, padx=15)
panel.pack(fill="x")
lbl1 = tk.Label(panel, text="Kecepatan Udara v (m/s):", bg="#2F3640", fg="white", font=("Segoe UI", 9, "bold"))
lbl1.pack(side="left", padx=(0, 5))
ent1 = tk.Entry(panel, width=10, font=("Segoe UI", 10, "bold"), justify="center")
ent1.insert(0, "50"); ent1.pack(side="left", padx=(0, 15))
lbl2 = tk.Label(panel, text="Massa Jenis Cairan (kg/m³):", bg="#2F3640", fg="white", font=("Segoe UI", 9, "bold"))
lbl2.pack(side="left", padx=(0, 5))
ent2 = tk.Entry(panel, width=10, font=("Segoe UI", 10, "bold"), justify="center")
ent2.insert(0, "1000"); ent2.pack(side="left", padx=(0, 15))

def proses_input(event=None):
    global val_a, val_b, h_air, pts
    try:
        a, b = float(ent1.get()), float(ent2.get())
        if a > 0 and b > 0:
            val_a, val_b, h_air, pts = a, b, None, list()
            lbl_err.config(text="")
        else: lbl_err.config(text="Masukkan angka > 0!")
    except ValueError: lbl_err.config(text="Input harus berupa angka!")

tk.Button(panel, text="▶ Jalankan Simulasi", command=proses_input, bg="#00B894", fg="white",
          font=("Segoe UI", 9, "bold"), relief="flat", padx=14, pady=4, cursor="hand2").pack(side="left")
root.bind("<Return>", proses_input)
lbl_err = tk.Label(panel, text="", bg="#2F3640", fg="#FF7675", font=("Segoe UI", 9, "bold"))
lbl_err.pack(side="left", padx=10)

info = tk.Label(root, text="", font=("Consolas", 10, "bold"), bg="#192A56", fg="#FBC531", pady=7)
info.pack(fill="x")
cv = tk.Canvas(root, bg="#DFF9FB", highlightthickness=0)
cv.pack(fill="both", expand=True)

def kotak_rumus(judul, baris):
    cv.create_rectangle(15, 15, 390, 47 + len(baris)*18, fill="#1E272E", outline="#00D8D6", width=2)
    cv.create_text(26, 29, text=judul, anchor="w", fill="#00D8D6", font=("Segoe UI", 9, "bold"))
    for idx, teks in enumerate(baris):
        cv.create_text(26, 49 + idx*18, text=teks, anchor="w", fill="#F5F6FA", font=("Consolas", 8))

def gambar_pesawat(cx, cy, roda):
    cv.create_polygon(cx-115,cy-8, cx-142,cy-58, cx-118,cy-58, cx-85,cy-8, fill="#D63031", outline="#2C3E50", width=2)
    cv.create_line(cx-132, cy-42, cx-105, cy-42, fill="white", width=3)
    cv.create_polygon(cx-110,cy-2, cx-135,cy-12, cx-125,cy+2, cx-95,cy+4, fill="#B2BEC3", outline="#2C3E50", width=1.5)
    if roda:
        cv.create_line(cx+85, cy+16, cx+88, cy+32, fill="#2D3436", width=3)
        cv.create_oval(cx+82, cy+28, cx+94, cy+40, fill="#2D3436", outline="#636E72", width=2)
        cv.create_line(cx-15, cy+18, cx-15, cy+32, fill="#2D3436", width=4)
        cv.create_oval(cx-23, cy+27, cx-7, cy+41, fill="#2D3436", outline="#636E72", width=2)
    cv.create_polygon(cx-125,cy-6, cx-85,cy-18, cx+75,cy-18, cx+112,cy-10, cx+135,cy+2,
                      cx+128,cy+12, cx+95,cy+18, cx-80,cy+18, cx-125,cy+4, fill="white", outline="#2C3E50", width=2, smooth=True)
    cv.create_line(cx-105, cy+2, cx+115, cy+2, fill="#0984E3", width=4)
    cv.create_line(cx-100, cy+6, cx+108, cy+6, fill="#D63031", width=2)
    cv.create_polygon(cx+86,cy-13, cx+106,cy-10, cx+114,cy-3, cx+86,cy-3, fill="#2D3436", outline="#00D8D6")
    for wx in range(-65, 70, 14): cv.create_oval(cx+wx-3, cy-9, cx+wx+3, cy-3, fill="#74B9FF", outline="#2C3E50")
    cv.create_polygon(cx-35,cy+4, cx-5,cy-10, cx+48,cy+6, cx-5,cy+13, fill="#DFE6E9", outline="#2C3E50", width=2, smooth=True)
    cv.create_rectangle(cx+2, cy+12, cx+32, cy+24, fill="#636E72", outline="#2C3E50", width=1.5)
    cv.create_oval(cx+28, cy+12, cx+35, cy+24, fill="#2D3436", outline="#2C3E50")
def update():
    global t, pts, bg_pts, y_pos, h_air
    t += 0.16
    cv.delete("all")
    m, a, b = mode.get(), val_a, val_b

    if m == 1:
        H = max(2.0, min(14.0, a))
        h = max(0.5, min(H - 0.3, b))
        hb = H - h
        v = math.sqrt(2 * 9.8 * h)
        xmax = v * math.sqrt(2 * hb / 9.8)
        h_air = H if (h_air is None or h_air > H) else max(hb, h_air - 0.015)
        ty, sk, xt = 385, 21, 160
        cv.create_oval(740, 20, 800, 80, fill="#FBC531", outline="")
        for cx_aw in (320, 520, 680):
            ax = (cx_aw + t * 4) % 880
            cv.create_oval(ax, 30, ax+60, 60, fill="white", outline="")
            cv.create_oval(ax+20, 20, ax+80, 55, fill="white", outline="")
        cv.create_rectangle(0, ty, 880, 470, fill="#6AB04C", outline="")
        cv.create_rectangle(0, ty+10, 880, 470, fill="#574B90", outline="")
        yp, yl = ty - h_air*sk, ty - hb*sk
        cv.create_rectangle(70, yp, xt, ty, fill="#3498DB", outline="")
        cv.create_line(70, ty-H*sk, 70, ty, xt, ty, xt, ty-H*sk, width=4, fill="#2C3E50")
        cv.create_oval(xt-5, yl-5, xt+5, yl+5, fill="#EB4D4B", outline="")
        xj = min(840, xt + xmax*sk)
        cv.create_line(xt, ty+20, xj, ty+20, arrow=tk.BOTH, fill="#FBC531", width=2)
        cv.create_text((xt+xj)/2, ty+34, text=f"Jarak Pancaran: {xmax:.2f} m", fill="white", font=("Segoe UI", 9, "bold"))
        if h_air - hb > 0.05:
            vn = math.sqrt(2 * 9.8 * (h_air - hb))
            for _ in range(2): pts.append({"x": xt, "y": yl + random.uniform(-2, 2), "dt": 0.0, "v": vn, "j": False})
        for p in list(pts):
            p.update({"dt": p.get("dt") + 0.055})
            if not p.get("j"):
                px, py = p.get("x") + p.get("v")*sk*p.get("dt"), p.get("y") + 0.5*9.8*sk*(p.get("dt")**2)
                if py >= ty: p.update({"j": True, "x": px, "y": ty, "dt": 0.0})
                else: cv.create_oval(px-3, py-3, px+3, py+3, fill="#0984E3", outline="")
            else:
                px, py = p.get("x") + random.uniform(-18, 18)*p.get("dt"), p.get("y") - abs(math.sin(p.get("dt")*18))*16
                cv.create_oval(px-2, py-2, px+2, py+2, fill="#74B9FF", outline="")
                if p.get("dt") > 0.3: pts.remove(p)
        kotak_rumus("TORRICELLI (Teorema Kebocoran Tangki)", (
            "Konsep: Energi potensial air -> energi kinetik",
            f"v = √(2·g·h) = √(2·9.8·{h:.1f}) = {v:.2f} m/s",
            f"x = 2·√(h·(H-h)) = 2·√({h:.1f}·{hb:.1f}) = {xmax:.2f} m",
            "Ket: h = kedalaman lubang, H = tinggi air"
        ))
        info.config(text=f"TORRICELLI | Kecepatan (v) = {v:.2f} m/s | Jarak Maks (x_max) = {xmax:.2f} m")

    elif m == 2:
        rho, w = a / b, a * 9.8
        fa = w if rho < 1000 else 1000 * b * 9.8
        target = 165 - 45*(1 - rho/1000) + math.sin(t)*4 if rho < 1000 else (245 if abs(rho-1000)<15 else 320)
        y_pos += (target - y_pos) * 0.1
        gel = list((295, 385))
        for x in range(295, 815, 10): gel.extend((x, 165 + math.sin(x*0.04 + t)*4))
        gel.extend((810, 385))
        cv.create_polygon(gel, fill="#48DBFB", outline="")
        cv.create_line(295, 80, 295, 385, 810, 385, 810, 80, width=4, fill="#2C3E50")
        if random.random() < 0.45: pts.append({"x": random.randint(315, 790), "y": 375, "r": random.randint(2, 5)})
        for g in list(pts):
            g.update({"y": g.get("y") - 2.5})
            cv.create_oval(g.get("x")-g.get("r"), g.get("y")-g.get("r"), g.get("x")+g.get("r"), g.get("y")+g.get("r"), outline="white", width=1.5)
            if g.get("y") < 170: pts.remove(g)
        if not bg_pts:
            for _ in range(5): bg_pts.append({"x": random.randint(320, 770), "y": random.randint(195, 355), "dx": random.choice((-2, 2)), "c": "#FF9F43"})
        for ik in bg_pts:
            ik.update({"x": ik.get("x") + ik.get("dx")})
            if ik.get("x") < 315 or ik.get("x") > 785: ik.update({"dx": -ik.get("dx")})
            fx, fy, d = ik.get("x"), ik.get("y") + math.sin(t + ik.get("x")*0.05)*2, ik.get("dx")
            cv.create_oval(fx-10, fy-5, fx+10, fy+5, fill=ik.get("c"), outline="")
            cv.create_polygon(fx-d*5, fy, fx-d*9, fy-5, fx-d*9, fy+5, fill=ik.get("c"))
        cv.create_rectangle(515, y_pos, 575, y_pos+55, fill="#E58E26" if rho<1000 else "#2F3640", outline="black", width=2)
        cv.create_line(545, y_pos+27, 545, y_pos+85, arrow=tk.LAST, fill="#EB4D4B", width=3)
        cv.create_text(585, y_pos+75, text=f"W={w:.0f}N", fill="#EB4D4B", font=("Segoe UI", 8, "bold"))
        cv.create_line(545, y_pos+27, 545, y_pos-30, arrow=tk.LAST, fill="#009432", width=3)
        cv.create_text(585, y_pos-20, text=f"Fa={fa:.0f}N", fill="#009432", font=("Segoe UI", 8, "bold"))
        kotak_rumus("ARCHIMEDES (Gaya Apung Fluida)", (
            "Konsep: Gaya ke atas = berat fluida dipindah",
            f"ρ_benda = m / V = {a:.1f} / {b:.2f} = {rho:.0f} kg/m³",
            f"Berat (W) = m·g = {w:.1f} N | ρ_air = 1000 kg/m³",
            f"Gaya Apung (Fa) = ρ_air·g·V_celup = {fa:.1f} N"
        ))
        st = "TERAPUNG" if rho < 1000 else ("MELAYANG" if abs(rho-1000)<15 else "TENGGELAM")
        info.config(text=f"ARCHIMEDES | Massa Jenis = {rho:.0f} kg/m³ | Gaya Apung = {fa:.1f} N | Status: {st}")

    elif m == 3:
        f2, wm = a * 25, b * 9.8
        naik = f2 >= wm
        y_pos += ((75 if naik else 0) - y_pos) * 0.1
        yp1, yp2 = 190 + y_pos*0.8, 280 - y_pos
        if not pts:
            for _ in range(35): pts.append({"x": random.randint(305, 785), "y": random.randint(335, 375)})
        cv.create_rectangle(295, yp1+15, 365, 385, fill="#F39C12", outline="")
        cv.create_rectangle(365, 330, 605, 385, fill="#F39C12", outline="")
        cv.create_rectangle(605, yp2+15, 795, 385, fill="#F39C12", outline="")
        for p in pts:
            nx = p.get("x") + (4 if naik else 1)
            p.update({"x": 305 if nx > 785 else nx})
            cv.create_oval(p.get("x")-2, p.get("y")-2, p.get("x")+2, p.get("y")+2, fill="#FBC531", outline="")
        cv.create_line(295, 130, 295, 385, 795, 385, 795, 150, width=4, fill="#2C3E50")
        cv.create_line(365, 130, 365, 330, 605, 330, 605, 150, width=4, fill="#2C3E50")
        cv.create_rectangle(297, yp1, 363, yp1+15, fill="#7F8C8D")
        cv.create_rectangle(607, yp2, 793, yp2+15, fill="#7F8C8D")
        cv.create_line(330, yp1-55, 330, yp1-5, arrow=tk.LAST, fill="#D63031", width=4)
        cv.create_text(330, yp1-68, text=f"F1 = {a:.0f} N", font=("Segoe UI", 9, "bold"), fill="#D63031")
        cv.create_line(700, yp2+65, 700, yp2+20, arrow=tk.LAST, fill="#009432", width=4)
        cv.create_text(700, yp2+78, text=f"F2 = {f2:.0f} N", font=("Segoe UI", 9, "bold"), fill="#009432")
        mx = 630 + (random.randint(-2, 2) if not naik else 0)
        cv.create_rectangle(mx, yp2-34, mx+140, yp2-8, fill="#0984E3", outline="#1E272E", width=2)
        cv.create_polygon(mx+20, yp2-34, mx+40, yp2-56, mx+105, yp2-56, mx+120, yp2-34, fill="#74B9FF", outline="#1E272E", width=2)
        cv.create_oval(mx+18, yp2-16, mx+38, yp2, fill="#2D3436"); cv.create_oval(mx+102, yp2-16, mx+122, yp2, fill="#2D3436")
        cv.create_text(mx+70, yp2-21, text=f"{b:.0f} kg", fill="white", font=("Segoe UI", 8, "bold"))
        kotak_rumus("HUKUM PASCAL (Tekanan Ruang Tertutup)", (
            "Konsep: Tekanan diteruskan merata ke segala arah",
            "P1 = P2  ->  F1 / A1 = F2 / A2  (Rasio A2/A1 = 25)",
            f"F2 = F1 · 25 = {a:.0f} · 25 = {f2:,.0f} N",
            f"Syarat terangkat: F2 ≥ W_mobil ({wm:,.0f} N)"
        ))
        info.config(text=f"PASCAL | F2 = {f2:,.0f} N | Berat Mobil = {wm:,.0f} N | {'TERANGKAT!' if naik else 'GAYA KURANG!'}")
    elif m == 4:
        rasio = max(1.5, min(5.0, b))
        v2 = a * rasio
        dh = min(115, (0.5 * (v2**2 - a**2) / 9.8) * 15)
        if len(pts) < 65:
            pts = list()
            for _ in range(65): pts.append({"x": random.randint(60, 800), "yr": random.uniform(-0.8, 0.8)})
        r1, r2, cy = 55, int(55 / math.sqrt(rasio)), 325
        h2 = max(15, 130 - dh)
        cv.create_polygon(60,cy-r1, 270,cy-r1, 360,cy-r2, 500,cy-r2, 590,cy-r1, 800,cy-r1,
                          800,cy+r1, 590,cy+r1, 500,cy+r2, 360,cy+r2, 270,cy+r1, 60,cy+r1, fill="#81ECEC", outline="#2C3E50", width=3)
        cv.create_rectangle(220, cy-r1-110, 242, cy-r1, fill="#00CEC9", outline="#2C3E50", width=2)
        cv.create_rectangle(418, cy-r2-h2, 440, cy-r2, fill="#00CEC9", outline="#2C3E50", width=2)
        cv.create_line(242, cy-r1-110, 440, cy-r1-110, dash=(4, 4), fill="#D63031")
        cv.create_line(429, cy-r1-110, 429, cy-r2-h2, arrow=tk.BOTH, fill="#D63031", width=2)
        cv.create_text(465, (cy-r1-110 + cy-r2-h2)/2, text="Δh", fill="#D63031", font=("Segoe UI", 9, "bold"))
        for p in pts:
            sempit = 360 <= p.get("x") <= 500
            rl = r2 if sempit else r1
            kec = min(24, a * 2.2 * (rasio if sempit else 1))
            nx = p.get("x") + kec
            p.update({"x": 60 if nx > 800 else nx})
            cv.create_line(p.get("x")-kec, cy+p.get("yr")*(rl-6), p.get("x"), cy+p.get("yr")*(rl-6), fill="#D63031" if sempit else "#0984E3", width=3)
        kotak_rumus("EFEK VENTURI (Aliran Pipa Menyempit)", (
            "Konsep: Pipa sempit -> v naik, tekanan P turun",
            f"Kontinuitas: v2 = v1·(A1/A2) = {a:.1f}·{rasio:.1f} = {v2:.1f} m/s",
            "Bernoulli: ΔP = P1 - P2 = ½·ρ·(v2² - v1²)",
            "Ket: Tekanan rendah di leher -> kolom air turun"
        ))
        info.config(text=f"VENTURI | v1 = {a:.1f} m/s | v2 = {v2:.1f} m/s")

    elif m == 5:
        va, vb = a * 1.35, a * 0.9
        fl, w = 0.5 * 1.225 * (va**2 - vb**2) * 28, b * 9.8
        terbang = fl > w
        y_pos += ((115 if terbang else 0) - y_pos) * 0.07
        cy, cx = 335 - y_pos + (math.sin(t)*3 if terbang else 0), 470
        if len(pts) < 55:
            pts = list()
            for _ in range(55): pts.append({"x": random.randint(0, 880), "y": random.randint(-110, 110)})
        for cx_aw, y_aw, sk_aw in ((320, 45, 1.0), (540, 30, 1.2), (760, 65, 0.9)):
            ax = (cx_aw - t * a * 0.18) % 920 - 40
            cv.create_oval(ax, y_aw, ax+70*sk_aw, y_aw+30*sk_aw, fill="white", outline="")
            cv.create_oval(ax+20*sk_aw, y_aw-12*sk_aw, ax+85*sk_aw, y_aw+24*sk_aw, fill="white", outline="")
        cv.create_rectangle(0, 375, 880, 460, fill="#636E72", outline="")
        cv.create_line(0, 375, 880, 375, fill="#FBC531", width=3)
        for x in range(0, 920, 65):
            off = int((t * a * 0.65) % 65)
            cv.create_rectangle(x-off, 405, x+32-off, 412, fill="white", outline="")
        if random.random() < 0.7: bg_pts.append({"x": cx - 5, "y": cy + 18, "r": random.uniform(3, 6)})
        for jp in list(bg_pts):
            jp.update({"x": jp.get("x") - (a / 3.5), "r": jp.get("r") + 0.25})
            cv.create_oval(jp.get("x")-jp.get("r"), jp.get("y")-jp.get("r")*0.5, jp.get("x")+jp.get("r"), jp.get("y")+jp.get("r")*0.5, fill="#F5F6FA", outline="")
            if jp.get("x") < 100 or jp.get("r") > 18: bg_pts.remove(jp)
        for p in pts:
            atas = p.get("y") < 0
            vp = (va if atas else vb) / 4.0
            p.update({"x": (p.get("x") - vp) % 880})
            dx = p.get("x") - cx
            leng = (-34 if atas else 16) * math.cos(dx/150 * 1.57) if -150 < dx < 150 else 0
            cv.create_line(p.get("x")+vp, cy+p.get("y")+leng, p.get("x"), cy+p.get("y")+leng, fill="#FF7675" if atas else "#0984E3", width=2)
        gambar_pesawat(cx, cy, roda=(y_pos < 35))
        cv.create_line(cx+5, cy-22, cx+5, cy-82, arrow=tk.LAST, fill="#00B894", width=3)
        cv.create_text(cx+62, cy-72, text=f"Gaya Angkat: {fl:,.0f} N", fill="#00B894", font=("Segoe UI", 8, "bold"))
        cv.create_line(cx+5, cy+22, cx+5, cy+82, arrow=tk.LAST, fill="#D63031", width=3)
        cv.create_text(cx+55, cy+72, text=f"Berat: {w:,.0f} N", fill="#D63031", font=("Segoe UI", 8, "bold"))
        kotak_rumus("BERNOULLI: GAYA ANGKAT SAYAP (LIFT)", (
            "Konsep: Udara atas cepat (P rendah) vs bawah lambat",
            f"v_atas = {va:.1f} m/s | v_bawah = {vb:.1f} m/s",
            f"Lift = ½·ρ·(v_atas² - v_bawah²)·A = {fl:,.0f} N",
            f"Syarat terbang: Lift > Berat ({w:,.0f} N)"
        ))
        info.config(text=f"AERODINAMIKA | Lift = {fl:,.0f} N | Berat = {w:,.0f} N | {'✈️ LEPAS LANDAS!' if terbang else '🛫 DI LANDASAN'}")

    elif m == 6:
        rho_cair = max(500.0, b)
        delta_p = 0.5 * 1.225 * (a ** 2)
        h_mano = delta_p / (rho_cair * 9.8)
        dh_px = min(48, h_mano * 160)
        y_kiri, y_kanan = 370 + dh_px/2, 370 - dh_px/2
        if len(pts) < 48:
            pts = list()
            for _ in range(48): pts.append({"x": random.randint(40, 840), "y": random.randint(135, 255)})
        kec = min(24, max(3, a * 0.25))
        for p in pts:
            if 435 <= p.get("x") <= 455 and 175 <= p.get("y") <= 205:
                p.update({"x": p.get("x") + 0.3})
                if p.get("x") > 455: p.update({"x": 40, "y": random.randint(135, 255)})
                cv.create_oval(p.get("x")-4, p.get("y")-4, p.get("x")+4, p.get("y")+4, fill="#D63031", outline="")
            else:
                p.update({"x": p.get("x") + kec})
                oy = (-14 if p.get("y") < 190 else 14) if (420 <= p.get("x") <= 620 and 160 <= p.get("y") <= 220) else 0
                if p.get("x") > 850: p.update({"x": 40, "y": random.randint(135, 255)})
                cv.create_line(p.get("x")-kec, p.get("y")+oy, p.get("x"), p.get("y")+oy, fill="#0984E3", width=2.5)
        
        # Tabung Pitot digeser ke kanan (x=450) & ke bawah (y=175) agar bebas dari kotak rumus
        cv.create_oval(442, 183, 456, 197, fill="#D63031", outline="white", width=1.5)
        cv.create_text(385, 228, text="Titik Stagnasi (v = 0)\nTekanan Tinggi (P_total)", fill="#D63031", font=("Segoe UI", 8, "bold"))
        
        cv.create_polygon(450,175, 620,175, 620,305, 604,305, 604,205, 450,205, fill="#B2BEC3", outline="#2C3E50", width=2)
        cv.create_polygon(450,184, 594,184, 594,305, 582,305, 582,196, 450,196, fill="#DFE6E9", outline="#2C3E50", width=1.5)
        cv.create_rectangle(525, 175, 535, 184, fill="#DFF9FB", outline="#2C3E50", width=1.5)
        cv.create_text(535, 148, text="Lubang Statis (v)\nTekanan Rendah (P_statis)", fill="#0984E3", font=("Segoe UI", 8, "bold"))
        
        cv.create_line(588, 305, 588, 430, 688, 430, 688, 305, width=16, fill="#BDC3C7", capstyle="round", joinstyle="round")
        cv.create_line(588, 305, 588, 430, 688, 430, 688, 305, width=10, fill="#F5F6FA", capstyle="round", joinstyle="round")
        cv.create_line(588, y_kiri, 588, 430, 688, 430, 688, y_kanan, width=10, fill="#EB4D4B", capstyle="butt", joinstyle="round")
        
        if dh_px > 3:
            cv.create_line(588, y_kiri, 705, y_kiri, dash=(3, 3), fill="#2C3E50")
            cv.create_line(688, y_kanan, 705, y_kanan, dash=(3, 3), fill="#2C3E50")
            cv.create_line(702, y_kiri, 702, y_kanan, arrow=tk.BOTH, fill="#D63031", width=2)
            cv.create_text(748, (y_kiri+y_kanan)/2, text=f"Δh = {h_mano*100:.2f} cm", fill="#D63031", font=("Segoe UI", 9, "bold"))
            
        kotak_rumus("TABUNG PITOT (Pengukur Laju Aliran)", (
            "Konsep: Ujung depan stop aliran (v=0 -> P_total)",
            f"ΔP = P_total - P_statis = ½·ρ_udara·v² = {delta_p:,.1f} Pa",
            f"Δh = ΔP / (ρ_cair·g) = {h_mano*100:.2f} cm",
            "Ket: Selisih tekanan mendorong cairan manometer"
        ))
        info.config(text=f"TABUNG PITOT | Kecepatan Udara = {a:.1f} m/s | ΔP = {delta_p:,.1f} Pa | Δh = {h_mano*100:.2f} cm")

    root.after(28, update)

update()
root.mainloop()
