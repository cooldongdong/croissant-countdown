"""把 src.html 用到的字抓成子集字型，內嵌進 index.html（離線可用）；聽拍子的模型權重 ear.b64 也一起放進去。"""
import base64, re, subprocess, urllib.parse
src = open('src.html', encoding='utf-8').read()
def get(u):
    return subprocess.run(['curl', '-sSf', '-A', 'Mozilla/5.0 (Macintosh) AppleWebKit/537.36 Chrome/130.0 Safari/537.36', u], check=True, capture_output=True).stdout
def face(name, family, weight, text):
    out = []
    for i in range(0, len(text), 300):                                 # 一次要太多字，Google 會改給整套字型，所以分批抓
        part = text[i:i + 300]; css = get(f'https://fonts.googleapis.com/css2?family={family}&text={urllib.parse.quote(part)}').decode()
        urls = re.findall(r'url\((.*?)\)', css); assert len(urls) == 1, css[:400]
        b = base64.b64encode(get(urls[0])).decode(); only = ','.join(f'U+{ord(c):X}' for c in part)
        out.append(f'@font-face{{font-family:"{name}";font-weight:{weight};src:url(data:font/woff2;base64,{b}) format("woff2");unicode-range:{only}}}')
    return '\n'.join(out)
body = re.sub(r'/\*.*?\*/', '', src[src.index('<body>'):], flags=re.S)
body = re.sub(r'(?<!:)//.*', '', body)                                # 註解裡的字不用收進字型
han = ''.join(sorted(set(re.findall(r'[\u3000-\u9fff\uff00-\uffef]', body)))) + '0123456789 ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz'
D = '0123456789:'
fonts = '\n'.join([face('KS Digits', 'Bagel+Fat+One', 400, D), face('KS Sans', 'Noto+Sans+TC:wght@900', 900, han),
    face('KS Soft', 'Noto+Sans+TC:wght@500', 500, han), face('KS Serif', 'Noto+Serif+TC:wght@500', 500, han),
    face('KS Maru', 'Zen+Maru+Gothic:wght@500', 500, D), face('KS Plain', 'Inter:wght@300', 500, D),
    face('KS Mincho', 'Shippori+Mincho:wght@400', 500, D), face('KS Jost', 'Jost:wght@400', 500, D)])
open('index.html', 'w', encoding='utf-8').write(src.replace('/*FONTS*/', fonts).replace('/*EAR*/', open('ear.b64').read().strip()))
print('ok', len(fonts), '中文字', len(han) - 63)
