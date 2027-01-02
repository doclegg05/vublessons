"""Build the Money Management course. Run: python3 scripts/mm/build.py"""
import importlib
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True

import guided  # noqa: E402
import office  # noqa: E402
import practice  # noqa: E402

COURSE = HERE.parents[1] / 'courses' / 'money-management'


def main():
    files = COURSE / 'files'
    files.mkdir(exist_ok=True)
    office.write_all(files)
    practice.build(COURSE)
    for n in range(1, 7):
        if not (HERE / f'week{n}.py').exists():
            continue
        target = COURSE / 'weeks' / f'week-{n:02}'
        target.mkdir(parents=True, exist_ok=True)
        print(f'Week {n}:', guided.build_week(n, importlib.import_module(f'week{n}').WEEK, target), 'slides')
    if (HERE / 'pages.py').exists():
        importlib.import_module('pages').build(COURSE)


if __name__ == '__main__':
    main()
