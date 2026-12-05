# 依 cafes.geojson 產生真實街道地圖預覽圖 preview.png（OpenStreetMap 圖資），供備忘錄連結卡顯示
import json
from staticmap import StaticMap, CircleMarker
from staticmap.staticmap import _lon_to_x, _lat_to_y
from PIL import ImageDraw, ImageFont

data = json.load(open("cafes.geojson", encoding="utf-8"))
m = StaticMap(1200, 630, padding_x=70, padding_y=70,
              url_template="https://tile.openstreetmap.org/{z}/{x}/{y}.png",
              headers={"User-Agent": "tokyo-morning-cafe-preview (github.com/Tony1020-ku/tokyo-morning-cafe)"})
pts = []
for f in data["features"]:
    lng, lat = f["geometry"]["coordinates"]
    pts.append((lng, lat, f["properties"]["no"]))
    m.add_marker(CircleMarker((lng, lat), "white", 34))
    m.add_marker(CircleMarker((lng, lat), "#ef7d1a", 28))
img = m.render()
d = ImageDraw.Draw(img)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 18)
except Exception:
    font = ImageFont.load_default()
for lng, lat, no in pts:
    x, y = m._x_to_px(_lon_to_x(lng, m.zoom)), m._y_to_px(_lat_to_y(lat, m.zoom))
    d.text((x, y), str(no), fill="white", font=font, anchor="mm")
d.rectangle([0, 0, 1200, 64], fill=(59, 36, 23))
try:
    tf = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
except Exception:
    tf = font
d.text((28, 32), f"Tokyo Morning Cafe  ·  {len(pts)} spots", fill="white", font=tf, anchor="lm")
d.text((1186, 622), "© OpenStreetMap contributors", fill=(60, 60, 60), font=ImageFont.load_default(), anchor="rd")
img.save("preview.png")
