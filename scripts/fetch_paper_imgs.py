import urllib.request, re, os

os.makedirs(r'E:\VanDe_AI\docs\assets\paper_figs', exist_ok=True)
for aid in ['2503.00955v1', '2412.15308v1']:
    url = f'https://arxiv.org/html/{aid}'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        with urllib.request.urlopen(req) as resp:
            html = resp.read().decode('utf-8', errors='ignore')
            imgs = re.findall(r'<img[^>]+src=["\']([^"\']+)["\']', html)
            print(f'Paper {aid} HTML found! Images ({len(imgs)}): {imgs[:6]}')
            for img_src in imgs:
                if any(ext in img_src.lower() for ext in ['.png', '.jpg', '.jpeg', '.webp']):
                    full_img_url = f'https://arxiv.org/html/{aid}/{img_src}'
                    img_name = f"{aid.split('v')[0]}_{os.path.basename(img_src)}"
                    target_file = os.path.join(r'E:\VanDe_AI\docs\assets\paper_figs', img_name)
                    try:
                        urllib.request.urlretrieve(full_img_url, target_file)
                        print(f"Downloaded {full_img_url} -> {target_file}")
                    except Exception as err:
                        print(f"Failed to dl {full_img_url}: {err}")
    except Exception as e:
        print(f'Paper {aid} error: {e}')
