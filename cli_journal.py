# Capstone: CLI Journal
import argparse
import sys
import datetime
import uuid
import json
import os
from collections import Counter

command = sys.argv[1]

def add_fn():
    with open('entries.json', 'a', encoding='utf-8') as json_file:
        entry = dict()
        title = input("title: ").strip()
        body = input("body: ").strip()
        if not title or not body:
            print("Title and Body can't be empty.")
            return
        entry['entry_id'] = str(uuid.uuid4())
        entry['title'] = title 
        entry['body'] = body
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
    chk = 0
    with open('entries.json', 'r', encoding='utf-8') as json_file:
        lines = json_file.readlines()
        # review: What if lines include million rows of data?
        for line in lines:
            if str(view_id) in line.strip("\n"):
                print(line)
                chk += 1
    if chk == 0:
        print(f"There's no entry with id: {view_id}.")

def search_fn(search_keyword):
    chk = 0
    with open('entries.json', 'r', encoding='utf-8') as json_file:
        for line in json_file:
            if not line.strip():
                continue
            entry = json.loads(line)
            if ((search_keyword in entry['title']) or (search_keyword in entry['body']) or (search_keyword in entry['tags'])):
                print(f"ID: {entry['entry_id']} \n Title: {entry['title']} \n Body: {entry['body']} \n Tags: {entry['tags']}")
                chk += 1
    if chk == 0:
        print("No matching keyword.")
                    
def delete_fn(delete_id):
    chk = 0
    # review: What happened if exception occured in innner with ~?
    with open('entries.json', 'r', encoding='utf-8') as json_file:
        with open('temp.json', 'w', encoding='utf-8') as temp_file:
            for line in json_file:
                if str(delete_id) not in line.strip("\n"):
                    temp_file.write(line)
                else:
                    chk += 1
                
    os.replace('temp.json', 'entries.json')
    if chk == 0:
        print(f"There's no entry with id: {delete_id}.")

def stats_fn():
    list_fn()
    tags_list = list()
    with open("entries.json", "r", encoding='utf-8') as json_file:
            for line in json_file:
                entry = json.loads(line)
                tags_list.extend(entry.get('tags', []))
    print(f"Total Number of tags: {len(tags_list)}")
    print(f"Number of each tags: {Counter(tags_list)}")

def main():
    parser = argparse.ArgumentParser(prog='entries.py')
    # review: There're options like dict, tuple to replace if ~ else.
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
        parser.add_argument('search')
        parser.add_argument('search_keyword')
        args = parser.parse_args()
        search_fn(args.search_keyword)
    elif command == 'delete':
        parser.add_argument('delete')
        parser.add_argument('delete_id')
        args = parser.parse_args()
        delete_fn(args.delete_id)
    elif command == 'stats':
        stats_fn()
    else:
        print("Use command properly")
        print("Available Commands: add, list, view <id>, search <id>, stats")
        print("e.g. python3 <filename> command")

if __name__ == '__main__':
    main()

'''
key points to remember in code reviews:

- Consider that the probability of errors increases as the amount of code grows.
- Develop a habit of writing code with the assumption that large volumes of data will be processed.
- When using specific syntax or features, don't just use them—think through how they actually work under the hood.
- Write code with as many edge cases and potential exceptions in mind as possible.
'''
