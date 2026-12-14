#!/usr/bin/env python3
"""跨平台脚本：更新各音乐源的 latest.js 文件"""

import shutil
from pathlib import Path

# 最新版本号映射（覆盖当前仓库全部可用音源目录）
VERSIONS: dict[str, str] = {
    'animemusic': '3.0.1',
    'anni': '7',
    'aya': '1.0.2',
    'feichangdao': '5',
    'fish': '1.10.0',
    'gdstudio': '1.0.1',
    'heimusic': '2.2.2-261031-fix',
    'helloworld': '260925',
    'jiexiang': '2.3.0',
    'kxh': '1.7.17',
    'lx': '9',
    'molan': '2.3.0',
    'nianxin': '1.0.1',
    'qingliang': '2.1.0',
    'quandouyao': '9.7',
    'shouji': '1.0.0-beta',
    'stellarwave': '3.2.0',
    'tongyi': '1.0.0',
    'wendingban': '1.0.3',
    'xigua': '1.40',
    'xinghai': '3.2.23',
    'yuningxi': '1.2.2',
    'doubao': '11.11'
}


def main() -> None:
    """将各源的指定版本文件复制为 latest.js"""
    script_dir = Path(__file__).parent.resolve()

    for source, version in VERSIONS.items():
        src = script_dir / source / f'{version}.js'
        dst = script_dir / source / 'latest.js'

        if src.exists():
            shutil.copy2(src, dst)
            print(f'✅ {source}: {version}.js → latest.js')
        else:
            print(f'❌ {source}: {version}.js 不存在')


if __name__ == '__main__':
    main()
