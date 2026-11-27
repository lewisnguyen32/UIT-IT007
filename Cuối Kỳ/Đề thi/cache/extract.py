from pathlib import Path
import hashlib
import json
import pdfplumber

root = Path(__file__).resolve().parent.parent
mapping = {
    'CK-2223-1': '[BHTCNPM] HDH 2022-2023 CK1.pdf',
    'CK-2223-2': '[BHTCNPM] HDH 2022-2023 CK2.pdf',
    'CK-2324-1': '[BHTCNPM] HDH 2023-2024 CK1.pdf',
    'CK-2324-2': '[BHTCNPM] HDH 2023-2024 CK2.pdf',
    'CK-2425-1': '[BHTCNPM] HDH 2024-2025 CK1.pdf',
}
manifest_path = root / 'cache' / 'manifest.json'
old = json.loads(manifest_path.read_text(encoding='utf-8')) if manifest_path.exists() else {}
manifest = {}
for code, name in mapping.items():
    source = root / name
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    target = root / 'cache' / (code + '.md')
    if code in old and old[code]['sha256'] == digest and target.exists():
        manifest[code] = old[code]
        continue
    with pdfplumber.open(source) as pdf:
        pages = [p.extract_text(layout=True) or '' for p in pdf.pages]
    empty = [i+1 for i, s in enumerate(pages) if len(s.strip()) < 30]
    lines = [f'# {code}', '', f'Nguồn: `{name}`. Trang đánh số theo PDF từ 1.', '', 'Văn bản trích tự động bằng pdfplumber; kiểm tra bản gốc khi bố cục, hình, bảng hoặc ký tự không rõ.', '']
    for i, page in enumerate(pages, 1):
        lines.extend([f'## Trang {i}', ''])
        if i in empty:
            lines.extend(['Trang không có lớp chữ. Xem ảnh trang đã render bên dưới; chưa có bản chép/OCR.', '', f'![Trang {i}]({code}-page-{i}.png)', ''])
        else:
            lines.extend(['```text', '\n'.join(line.rstrip() for line in page.splitlines()).strip('\n'), '```', ''])
    target.write_text('\n'.join(lines), encoding='utf-8')
    manifest[code] = {'source': name, 'sha256': digest, 'pages': len(pages), 'pages_with_little_or_no_text': empty, 'extraction': 'pdfplumber layout=True; images and layout require original PDF'}
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps(manifest, ensure_ascii=False, indent=2))
