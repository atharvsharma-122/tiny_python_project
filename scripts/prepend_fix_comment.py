# Fixing Error
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    count = 0
    for p in root.rglob('*.py'):
        try:
            text = p.read_text(encoding='utf-8')
        except Exception:
            continue
        lines = text.splitlines()
        if lines and lines[0].strip() == '# Fixing Error':
            continue
        if lines and lines[0].startswith('#!'):
            new_lines = [lines[0], '# Fixing Error'] + lines[1:]
        else:
            new_lines = ['# Fixing Error'] + lines
        new_text = '\n'.join(new_lines)
        if text.endswith('\n'):
            new_text += '\n'
        try:
            p.write_text(new_text, encoding='utf-8')
            count += 1
        except Exception:
            pass
    print(f'Updated {count} .py files')


if __name__ == '__main__':
    main()
