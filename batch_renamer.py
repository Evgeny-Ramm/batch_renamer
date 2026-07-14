#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# batch_renamer.py
# Массовое переименование файлов с цветным выводом и сменой регистра.

import os
import argparse
from colorama import init, Fore, Style

init(autoreset=True)

def preview_changes(files, changes):
    print(f"\n{Fore.CYAN}Предпросмотр переименования:{Style.RESET_ALL}")
    for old, new in changes:
        print(f"  {Fore.YELLOW}{old}{Style.RESET_ALL} -> {Fore.GREEN}{new}{Style.RESET_ALL}")

def execute_changes(directory, changes, dry_run=False):
    for old, new in changes:
        old_path = os.path.join(directory, old)
        new_path = os.path.join(directory, new)
        if os.path.exists(new_path):
            print(f"{Fore.RED}Предупреждение: {new} уже существует{Style.RESET_ALL}")
        elif dry_run:
            print(f"{Fore.YELLOW}[DRY RUN] {old} -> {new}{Style.RESET_ALL}")
        else:
            os.rename(old_path, new_path)
            print(f"{Fore.GREEN}Переименован: {old} -> {new}{Style.RESET_ALL}")

def main():
    parser = argparse.ArgumentParser(description="массовое переименование")
    parser.add_argument("directory", help="папка с файлами")
    parser.add_argument("--prefix", help="добавить префикс")
    parser.add_argument("--suffix", help="добавить суффикс")
    parser.add_argument("--replace", nargs=2, metavar=("OLD", "NEW"), help="заменить подстроку")
    parser.add_argument("--number", action="store_true", help="добавить номер")
    parser.add_argument("--case", choices=["upper", "lower", "title"], help="изменить регистр")
    parser.add_argument("--dry-run", action="store_true", help="сухой прогон")
    args = parser.parse_args()

    if not os.path.isdir(args.directory):
        print("Ошибка: папка не существует")
        return

    files = [f for f in os.listdir(args.directory) if os.path.isfile(os.path.join(args.directory, f))]
    if not files:
        print("Нет файлов для переименования")
        return

    changes = []
    for f in files:
        base, ext = os.path.splitext(f)
        new_name = f

        if args.prefix:
            new_name = args.prefix + new_name
        if args.suffix:
            new_name = base + args.suffix + ext
        if args.replace:
            new_name = base.replace(args.replace[0], args.replace[1]) + ext
        if args.number:
            new_name = f"{len(changes)+1:02d}_{new_name}"
        if args.case == "upper":
            new_name = new_name.upper()
        elif args.case == "lower":
            new_name = new_name.lower()
        elif args.case == "title":
            new_name = new_name.title()

        changes.append((f, new_name))

    preview_changes(files, changes)
    confirm = input(f"\n{Fore.CYAN}Выполнить переименование? (y/n): {Style.RESET_ALL}").lower()
    if confirm == 'y':
        execute_changes(args.directory, changes, args.dry_run)
    else:
        print("Отменено")

if __name__ == "__main__":
    main()
