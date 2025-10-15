import os

def find_large_files(base_dir='.', max_lines=500):
    for root, _, files in os.walk(base_dir):
        for f in files:
            if f.endswith('.py'):
                path = os.path.join(root, f)
                try:
                    with open(path, encoding='utf-8') as file:
                        line_count = sum(1 for _ in file)
                except (UnicodeDecodeError, FileNotFoundError):
                    continue
                if line_count > max_lines:
                    print(f"📦 {path} has {line_count} lines — consider splitting or refactoring")

if __name__ == "__main__":
    find_large_files()
