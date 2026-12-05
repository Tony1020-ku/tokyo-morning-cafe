# 依 cafes.geojson 產生真實街道地圖預覽圖 preview.png（OpenStreetMap 圖資），供備忘錄連結卡顯示
# 顏色依分類：早餐・咖啡＝橘、酒吧＝紫；店數多時只標號碼，店名看網頁
import json
from staticmap import StaticMap, CircleMarker
from staticmap.staticmap import _lon_to_x, _lat_to_y
from PIL import ImageDraw, ImageFont

COLORS = {"早餐・咖啡": "#ef7d1a", "酒吧": "#5b3a8c"}
B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
data = json.load(open("cafes.geojson", encoding="utf-8"))
m = StaticMap(1200, 630, padding_x=60, padding_y=90,
              url_template="https://tile.openstreetmap.org/{z}/{x}/{y}.png",
              headers={"User-Agent": "tokyo-morning-cafe-preview (github.com/Tony1020-ku/tokyo-morning-cafe)"})
pts = []
for f in data["features"]:
    lng, lat = f["geometry"]["coordinates"]
    p = f["properties"]
    c = COLORS.get(p.get("category"), "#ef7d1a")
    pts.append((lng, lat, p["no"]))
    m.add_marker(CircleMarker((lng, lat), "white", 26))
    m.add_marker(CircleMarker((lng, lat), c, 21))
img = m.render()
d = ImageDraw.Draw(img)
f13 = ImageFont.truetype(B, 12)
for lng, lat, no in pts:
    x, y = m._x_to_px(_lon_to_x(lng, m.zoom)), m._y_to_px(_lat_to_y(lat, m.zoom))
    d.text((x, y), str(no), fill="white", font=f13, anchor="mm")
d.rectangle([0, 0, 1200, 64], fill=(59, 36, 23))
d.text((28, 32), "Tokyo Cafe & Bar", fill="white", font=ImageFont.truetype(B, 34), anchor="lm")
counts = {}
for f in data["features"]:
    k = f["properties"].get("category", "")
    counts[k] = counts.get(k, 0) + 1
lf = ImageFont.truetype(B, 20)
x = 1180
for label, key in [("Bar", "酒吧"), ("Breakfast & Cafe", "早餐・咖啡")]:
    t = f"{label} {counts.get(key, 0)}"
    w = d.textlength(t, font=lf)
    d.text((x, 32), t, fill="white", font=lf, anchor="rm")
    d.ellipse([x - w - 26, 23, x - w - 8, 41], fill=COLORS[key])
    x -= w + 50
d.text((1186, 622), "© OpenStreetMap contributors", fill=(60, 60, 60), font=ImageFont.load_default(), anchor="rd")
img.save("preview.png")
