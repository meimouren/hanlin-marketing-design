"""Read-only image inventory and numbered contact sheets for style analysis."""
import argparse
import hashlib
import json
import os
import platform
import sys
from collections import Counter
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps


def _load_label_font(size: int = 16):
    candidates = []
    if platform.system() == 'Windows':
        fonts = Path(os.environ.get('WINDIR', r'C:\Windows')) / 'Fonts'
        candidates.extend([fonts / 'msyh.ttc', fonts / 'NotoSansSC-VF.ttf', fonts / 'arial.ttf'])
    elif platform.system() == 'Darwin':
        candidates.extend([
            Path('/System/Library/Fonts/PingFang.ttc'),
            Path('/Library/Fonts/Arial Unicode.ttf'),
            Path('/System/Library/Fonts/Helvetica.ttc'),
        ])
    else:
        candidates.extend([
            Path('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'),
            Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),
        ])
    for p in candidates:
        if p.exists():
            try:
                return ImageFont.truetype(str(p), size)
            except Exception:
                continue
    return ImageFont.load_default()


def main():
    if hasattr(sys.stdout, 'reconfigure'):
        sys.stdout.reconfigure(encoding='utf-8')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    args.source = args.source.resolve()
    args.output = args.output.resolve()
    if not args.source.is_dir():
        parser.error('Source must be an existing directory')
    if args.output == args.source or args.source in args.output.parents:
        parser.error('Output must be outside the source directory')
    args.output.mkdir(parents=True, exist_ok=True)
    font = _load_label_font(16)
    records, failures = [], []
    for path in sorted(args.source.rglob('*')):
        if path.suffix.lower() not in {'.jpg', '.jpeg', '.png', '.webp'}:
            continue
        try:
            with Image.open(path) as im:
                im.verify()
            with Image.open(path) as im:
                w, h = im.size
            rel = path.relative_to(args.source)
            records.append(dict(
                id=f'R{len(records)+1:04}',
                file=str(rel).replace('\\', '/'),
                group=rel.parts[0] if len(rel.parts) > 1 else 'marketing',
                width=w, height=h,
                sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
            ))
        except Exception as exc:
            failures.append(dict(file=str(path), error=str(exc)))
    groups = Counter(r['group'] for r in records)
    summary = dict(total=len(records), unique_hashes=len({r['sha256'] for r in records}),
                   groups=dict(groups), failures=failures)
    (args.output / 'inventory.json').write_text(
        json.dumps(dict(source=str(args.source), summary=summary, images=records), ensure_ascii=False, indent=2),
        encoding='utf-8'
    )
    selections = {}
    for group in ['marketing', 'infographic', 'honor', 'teacher']:
        selections[group] = [r for r in records if r['group'] == group]
    covers = [r for r in records if r['group'] == 'cover']
    selections['cover-sample'] = covers[::max(1, len(covers) // 36)][:36]
    sheet_index = []
    for group, selected in selections.items():
        for offset in range(0, len(selected), 20):
            batch = selected[offset:offset + 20]
            sheet = Image.new('RGB', (1440, 2180), '#e8e9ec')
            draw = ImageDraw.Draw(sheet)
            draw.text((20, 10), f'{group} / {offset + 1}-{offset + len(batch)}', font=font, fill='black')
            for i, record in enumerate(batch):
                x, y = (i % 4) * 360, 40 + (i // 4) * 428
                with Image.open(args.source / record['file']) as im:
                    thumb = ImageOps.contain(im.convert('RGB'), (344, 370))
                sheet.paste(thumb, (x + (360 - thumb.width) // 2, y))
                label = record['id'] + ' ' + Path(record['file']).name
                draw.text((x + 8, y + 374), label[:35], font=font, fill='black')
                draw.text((x + 8, y + 395), label[35:70], font=font, fill='black')
            name = f'{group}-{offset // 20 + 1:02}.jpg'
            sheet.save(args.output / name, quality=88)
            sheet_index.append(dict(sheet=name, ids=[r['id'] for r in batch]))
    (args.output / 'sheets.json').write_text(json.dumps(sheet_index, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
