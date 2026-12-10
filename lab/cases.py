"""情境定義。每張預測卡通常只改一兩個數字，複製一個情境改名即可。"""

TOY_FAULT = dict(depth=15000.0, length=200e3, width=80e3, slip=5.0,
                 strike=355.0, dip=20.0, rake=90.0, lat=20.0, lon=119.5)
TOY_LAYER = dict(x0=116.0, x1=124.0, y0=16.0, y1=24.0, dx_min=2.0, dt=3.0, bathy="synthetic")

CASES = {
    # 卡 01：第一次跑
    "toy": dict(run_time=3600.0, save_every=600.0, fault=TOY_FAULT, layer1=TOY_LAYER),
    # 卡 01：滑移量加倍
    "toy_slip10": dict(run_time=3600.0, save_every=600.0, fault={**TOY_FAULT, "slip": 10.0}, layer1=TOY_LAYER),
    # 卡 05：時間步放大
    "toy_dt30": dict(run_time=3600.0, save_every=600.0, fault=TOY_FAULT, layer1={**TOY_LAYER, "dt": 30.0}),
    # 卡 05 拷問：網格 2 → 1 角分，Δt 仍設 30 秒（看 CR_CHECK 改成多少、計算量變幾倍）
    "toy_dx1": dict(run_time=3600.0, save_every=600.0, fault=TOY_FAULT, layer1={**TOY_LAYER, "dx_min": 1.0, "dt": 30.0}),
    # 卡 05 拷問：非線性方程，Δt 仍設 30 秒（看 CR_CHECK 用 Cr=0.35 還是 0.4）
    "toy_nl": dict(run_time=3600.0, save_every=600.0, fault=TOY_FAULT, layer1={**TOY_LAYER, "dt": 30.0, "nonlinear": True}),
    # 卡 05：開放邊界對照牆邊界（跑 2 小時讓波碰到邊界）
    "toy_open2h": dict(run_time=7200.0, save_every=600.0, fault=TOY_FAULT, layer1=TOY_LAYER, bc=0),
    "toy_wall2h": dict(run_time=7200.0, save_every=600.0, fault=TOY_FAULT, layer1=TOY_LAYER, bc=2),
}

# 卡 08：真實台灣地形（需要先完成同一張卡的 etopo_to_xyz，產生 lab/data/taiwan_1min.xyz）。台灣北端到 25.3N，所以北界放到 26N。
# 卡 12、14 的 real_mw85、real_mw90、real_dx4、real_dx2 由你自己複製這一條改出來。
REAL_LAYER = {**TOY_LAYER, "y1": 26.0, "bathy": "data/taiwan_1min.xyz"}
CASES["real"] = dict(run_time=3600.0, save_every=600.0, fault=TOY_FAULT, layer1=REAL_LAYER,
                     gauges=[(120.3, 22.6)])   # 恆春外海附近的一個虛擬測站
