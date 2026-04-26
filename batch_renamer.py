#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Программа: batch_renamer
Назначение: массовое переименование файлов в папке
Возможности: добавить префикс, суффикс, заменить часть имени, добавить порядковый номер.
"""

import os

def add_prefix(files, prefix):
    """Возвращает список пар (старое_имя, новое_имя) для добавления префикса."""
    changes = []
    for f in files:
        new_name = prefix + f
        changes.append((f, new_name))
    return changes

def add_suffix(files, suffix):
    """Добавляет суффикс перед расширением."""
    changes = []
    for f in files:
        base, ext = os.path.splitext(f)   # разделяем имя и расширение
        new_name = base + suffix + ext
        changes.append((f, new_name))
    return changes

def replace_text(files, old, new):
    """Заменяет подстроку в имени файла (без учёта расширения)."""
    changes = []
    for f in files:
        base, ext = os.path.splitext(f)
        new_base = base.replace(old, new)
        new_name = new_base + ext
        changes.append((f, new_name))
    return changes

def add_numbering(files, start=1, digits=2):
    """Добавляет порядковый номер в начало имени."""
    changes = []
    for i, f in enumerate(files, start=start):
        num = str(i).zfill(digits)   # номер с ведущими нулями, например 01, 02
        new_name = num + "_" + f
        changes.append((f, new_name))
    return changes

def preview(changes):
    """Показывает таблицу изменений."""
    print("\nПредпросмотр переименования:")
    for old, new in changes:
        print(f"  {old} -> {new}")

def execute(changes, directory):
    """Выполняет переименование согласно списку изменений."""
    for old, new in changes:
        old_path = os.path.join(directory, old)
        new_path = os.path.join(directory, new)
        if os.path.exists(new_path):
            print(f"Предупреждение: {new} уже существует, пропускаем {old}")
        else:
            os.rename(old_path, new_path)
            print(f"Переименован: {old} -> {new}")

def main():
    print("=== Массовое переименование файлов ===")
    directory = input("Введите путь к папке: ").strip()
    directory = os.path.expanduser(directory)   # заменяет ~ на /home/ev
    if not os.path.isdir(directory):
        print("Ошибка: папка не существует")
        return

    # Получаем список файлов (только файлы, не подпапки)
    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    if not files:
        print("В папке нет файлов.")
        return

    print("\nВыберите действие:")
    print("1 - Добавить префикс")
    print("2 - Добавить суффикс")
    print("3 - Заменить текст в имени")
    print("4 - Добавить порядковый номер")
    choice = input("Ваш выбор (1-4): ").strip()

    if choice == '1':
        prefix = input("Введите префикс: ")
        changes = add_prefix(files, prefix)
    elif choice == '2':
        suffix = input("Введите суффикс: ")
        changes = add_suffix(files, suffix)
    elif choice == '3':
        old = input("Что заменить? ")
        new = input("На что заменить? ")
        changes = replace_text(files, old, new)
    elif choice == '4':
        start = int(input("Начинать с номера (по умолч. 1): ") or "1")
        digits = int(input("Количество цифр (по умолч. 2): ") or "2")
        changes = add_numbering(files, start, digits)
    else:
        print("Неверный выбор.")
        return

    preview(changes)
    confirm = input("\nВыполнить переименование? (y/n): ").lower()
    if confirm == 'y':
        execute(changes, directory)
        print("Готово.")
    else:
        print("Отменено.")

if __name__ == "__main__":
    main()
