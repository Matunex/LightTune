#!/usr/bin/env python3
"""Edit existing LightTune raster atlases without the original font generator.
Requires Pillow. Preserves alpha bytes and advances; not a vector font renderer.
"""
import argparse
import json
import re
from pathlib import Path
from PIL import Image

SIZES = (2, 3, 5)


def unpack(header):
    s = Path(header).read_text()
    result = {}
    for i in SIZES:
        m = re.search(rf'font{i}=\{{(\d+),(\d+),alpha{i},advance{i}\}};', s)
        w, h = map(int, m.groups())
        def array(name):
            v = re.search(rf'{name}{i}\[\]=\{{([^}}]*)\}};', s).group(1)
            return bytes(map(int, re.findall(r'\d+', v)))
        a, adv = array('alpha'), array('advance')
        if len(a) != w*h*96 or len(adv) != 95:
            raise ValueError(f'Unexpected atlas {i} dimensions')
        result[i] = (w, h, a, adv)
    return result


def extract(header, folder):
    folder.mkdir(parents=True, exist_ok=True)
    for i, (w, h, a, adv) in unpack(header).items():
        Image.frombytes('L', (w*16, h*6), a).save(folder / f'font{i}.png')
        (folder / f'font{i}.json').write_text(json.dumps({'cellW': w, 'cellH': h, 'advance': list(adv)}, indent=2)+'\n')


def encode(folder, header):
    lines = ['#pragma once', '// Inter (SIL OFL 1.1); rasterized ASCII atlas. See Inter-LICENSE.txt.', 'struct FontAtlas { int cellW, cellH; const unsigned char* alpha; const unsigned char* advance; };']
    for i in SIZES:
        meta = json.loads((folder / f'font{i}.json').read_text())
        w, h = meta['cellW'], meta['cellH']
        adv = bytes(meta['advance'])
        with Image.open(folder / f'font{i}.png') as im:
            if im.mode != 'L' or im.size != (w*16, h*6) or len(adv) != 95:
                raise ValueError(f'Unexpected atlas {i} dimensions or mode')
            a = im.tobytes()
        lines.append(f'static const unsigned char alpha{i}[]={{')
        lines.extend(','.join(map(str, a[j:j+48]))+',' for j in range(0,len(a),48))
        lines.extend(['};',f'static const unsigned char advance{i}[]={{'+','.join(map(str,adv))+'};',f'static const FontAtlas font{i}={{{w},{h},alpha{i},advance{i}}};'])
    header.write_text('\n'.join(lines)+'\n')


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode', choices=['extract','encode'])
    p.add_argument('header', type=Path)
    p.add_argument('folder', type=Path)
    args = p.parse_args()
    if args.mode == 'extract':
        extract(args.header, args.folder)
    else:
        encode(args.folder, args.header)
