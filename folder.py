from pathlib import Path

# Берём текущую рабочую папку, откуда запущен скрипт
current_dir = Path.cwd()

for item in current_dir.iterdir():
  if item.is_dir():
    # Задаём правило для нового имени (например, замена пробелов и нижний регистр)
    new_name = item.name.replace(" ", "_").lower()
    new_path = item.with_name(new_name)

    if new_path != item and not new_path.exists():
      item.rename(new_path)
      print(f"Переименовано: {item.name} -> {new_name}")

