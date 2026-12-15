import os
import json
from types import SimpleNamespace
from eudplib import *

# 같은 폴더의 ui_layout.json 자동 로드
_JSON_PATH = os.path.join(os.path.dirname(__file__), "ui_layout.json")

with open(_JSON_PATH, "r", encoding="utf-8") as _f:
    _RAW = json.load(_f)

_COLOR_CACHE = {}

def _color_db(code_int):
    """색상 코드 정수(예: 0x04)를 epScript Db("\x04")로 변환 (중복 생성 방지)"""
    if code_int not in _COLOR_CACHE:
        if code_int == 0:
            _COLOR_CACHE[code_int] = Db("")
        else:
            _COLOR_CACHE[code_int] = Db(bytes([code_int]))
    return _COLOR_CACHE[code_int]

def _build_page(page_data):
    page_ns = SimpleNamespace(
        NAME=page_data["name"],
        ALIGN=int(page_data.get("align", 0)),
        BTN_COUNT=0,
    )
    btn_count = 0

    for btn in page_data.get("buttons", []):
        bid = btn["id"]
        b_ns = SimpleNamespace(
            line=int(btn["line"]),
            x1=int(btn["x1"]),
            x2=int(btn["x2"]),
            align=int(btn.get("align", page_data.get("align", 0))),
            normalColor=_color_db(int(btn.get("normalColor", 4))),
            hoverColor=_color_db(int(btn.get("hoverColor", 23))),
            clickColor=_color_db(int(btn.get("clickColor", 4))),
            text=Db(btn.get("text", "")),
        )
        setattr(page_ns, bid, b_ns)
        btn_count += 1

    page_ns.BTN_COUNT = btn_count
    return page_ns

# 모든 페이지를 모듈 최상위 이름으로 자동 등록
# 예: uiLoader.shop.btnBuy.line / uiLoader.shop.btnBuy.x1
for _p in _RAW.get("pages", []):
    globals()[_p["name"]] = _build_page(_p)
