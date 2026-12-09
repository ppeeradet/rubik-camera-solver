"""สร้างไอคอน Rubik Solver (SVG + PNG) — รัน: python3 tools/make-icons.py (ต้องมี playwright + Chrome)"""
import math, os, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEX = dict(Y='#e6ec1a', B='#0aa2bb', R='#c21d2c', W='#f2f5f3', O='#e8570c', G='#46d41e')
INK = '#1c2230'
t = 58.0; s3 = math.sqrt(3) / 2
cx, cy = 256, 262
def pt(x, y): return (cx + x, cy + y)
# เวกเตอร์ของหน้าเอียง (หน่วย = 1 ช่อง)
U = (t * s3, -t * 0.5)   # ไปขวาบน
V = (t * s3, t * 0.5)    # ไปขวาล่าง
D = (0, t)               # ลงล่าง
def add(o, v, k): return (o[0] + v[0] * k, o[1] + v[1] * k)
def poly(p, fill, sw=0):
    return '<polygon points="%s" fill="%s"%s/>' % (' '.join('%.1f,%.1f' % q for q in p), fill, (' stroke="%s" stroke-width="%s" stroke-linejoin="round"' % (INK, sw)) if sw else '')
def face(o, a, b, grid):
    out = ''
    for r in range(3):
        for c in range(3):
            col = HEX[grid[r][c]]
            # หดช่องเข้าหาศูนย์กลางให้เกิดร่อง
            m = 0.07
            p0 = add(add(o, a, c + m), b, r + m); p1 = add(add(o, a, c + 1 - m), b, r + m)
            p2 = add(add(o, a, c + 1 - m), b, r + 1 - m); p3 = add(add(o, a, c + m), b, r + 1 - m)
            out += poly([p0, p1, p2, p3], col)
    return out
top_o = pt(-3 * t * s3, -1.5 * t)           # มุมซ้ายของหน้าบน
front_o = top_o                              # หน้าซ้าย (หน้า F) เริ่มที่มุมซ้ายบนของลูก
right_o = pt(0, 0)
# หน้าบน: เหลืองเป็นหลักผสมสีอื่นเล็กน้อย ให้ดูเป็นปริศนาที่กำลังจะแก้
topg = ['YYG', 'YYY', 'WYY']
frontg = ['BBB', 'BBO', 'BBB']
rightg = ['RRR', 'RRR', 'YRR']
body = ''
# ตัวลูก (พื้นสีเข้ม) ให้เห็นร่องระหว่างช่อง
hexpts = [add(top_o, U, 3), add(add(top_o, U, 3), V, 3), add(add(add(top_o, U, 3), V, 3), D, 3),
          add(add(top_o, V, 3), D, 3), add(top_o, D, 3), top_o]
# หน้าบนใช้แกน U (ซ้าย->ขวาบน) และ V (ขวาล่าง) ; หน้าซ้ายใช้ V (ไปขวาล่าง) และ D ; หน้าขวาใช้ U'(ขวาบน) และ D
# สร้าง polygon เงา/ตัวลูกจากสามหน้า
L = (-3 * t * s3, -1.5 * t); Tp = (0, -3 * t); Rr = (3 * t * s3, -1.5 * t); C0 = (0, 0)
Lb = (-3 * t * s3, 1.5 * t); Bt = (0, 3 * t); Rb = (3 * t * s3, 1.5 * t)
bodypoly = [pt(*Tp), pt(*Rr), pt(*Rb), pt(*Bt), pt(*Lb), pt(*L)]
body += poly(bodypoly, INK, 0)
# หน้าบน: origin = ซ้าย L, a = U (ไปขวาบน), b = V (ไปขวาล่าง)
body += face(pt(*L), U, V, topg)
# หน้าซ้าย (หน้า): origin = L, a = V (ไปขวาล่าง), b = D
body += face(pt(*L), V, D, frontg)
# หน้าขวา: origin = C0, a = U (ไปขวาบน), b = D
body += face(pt(*C0), U, D, rightg)
# ลูกศรบนหน้าบน: พิกัดในหน้า 0..100 แมปด้วย U,V ของทั้งหน้า (3 ช่อง)
ARROW = ('<path d="M50 14 A36 36 0 1 1 14 50" fill="none" stroke="#fff" stroke-width="19" stroke-linecap="round"/>'
         '<path d="M50 14 A36 36 0 1 1 14 50" fill="none" stroke="%s" stroke-width="10" stroke-linecap="round"/>'
         '<polygon points="-2,52 30,52 14,24" fill="%s" stroke="#fff" stroke-width="6" stroke-linejoin="round"/>') % (INK, INK)
o = pt(*L)
M = (3 * U[0] / 100, 3 * U[1] / 100, 3 * V[0] / 100, 3 * V[1] / 100, o[0], o[1])
body += '<g transform="matrix(%.4f %.4f %.4f %.4f %.1f %.1f)"><g transform="translate(50 50) scale(.86) translate(-50 -54)">%s</g></g>' % (M + (ARROW,))

def svg(scale=1.0):
    g = '<g transform="translate(256 256) scale(%.3f) translate(-256 -256)">%s</g>' % (scale, body)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">'
            '<defs><radialGradient id="bg" cx="50%%" cy="38%%" r="75%%"><stop offset="0" stop-color="#2b3550"/><stop offset="1" stop-color="#141925"/></radialGradient></defs>'
            '<rect width="512" height="512" fill="url(#bg)"/>%s</svg>') % g
open(os.path.join(root, 'icons/icon.svg'), 'w').write(svg(1.0))
open(os.path.join(root, 'icons/icon-maskable.svg'), 'w').write(svg(0.78))
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-sandbox'])
    for name, src, size in [('icon-180.png', 'icon.svg', 180), ('icon-192.png', 'icon.svg', 192), ('icon-512.png', 'icon.svg', 512),
                            ('icon-maskable-512.png', 'icon-maskable.svg', 512), ('favicon-32.png', 'icon.svg', 32)]:
        pg = b.new_page(viewport={'width': size, 'height': size})
        html = os.path.join(root, 'icons', '_t.html')
        open(html, 'w').write('<body style="margin:0"><img src="%s" width="%d" height="%d"></body>' % (src, size, size))
        pg.goto('file://' + html); pg.wait_for_timeout(200)
        pg.screenshot(path=os.path.join(root, 'icons', name)); pg.close()
    b.close()
os.remove(os.path.join(root, 'icons', '_t.html'))
print('ok')
