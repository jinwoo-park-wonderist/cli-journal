# Capstone: CLI Journal
import argparse
import sys
import datetime
import uuid
import json

command = sys.argv[1]

def add_fn():
    with open('entries.json', 'a', encoding='utf-8') as json_file:
        entry = dict()

        entry['entry_id'] = str(uuid.uuid4())
        entry['title'] = input("title: ")
        entry['body'] = input("body: ")
        entry['tags'] = input("tag: ").split(',')
        entry['date_time'] = str(datetime.datetime.now())

        json.dump(entry, json_file)
        json_file.write('\n')


def list_fn():
    with open('entries.json', 'r', encoding='utf-8') as json_file:
        lines = json_file.readlines()
        for line in reversed(lines):
            print(line)


def view_fn(view_id):
    with open('entries.json', 'r', encoding='utf-8') as json_file:
        lines = json_file.readlines()
        for line in lines:
            if str(view_id) in line.strip("\n"):
                print(line)

def search_fn():
    pass


def delete_fn():
    pass


def stats_fn():
    pass


def main():
    parser = argparse.ArgumentParser(prog='entries.py')
    if command == 'add':
        add_fn()
    elif command == 'list':
        list_fn()
    elif command == 'view':
        parser.add_argument('view')
        parser.add_argument('view_id')
        args = parser.parse_args()
        view_fn(args.view_id)
    elif command == 'search':
        pass
    elif command == 'delete':
        pass
    elif command == 'stats':
        pass
    else:
        pass


if __name__ == '__main__':
    main()
