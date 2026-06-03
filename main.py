from dotenv import load_dotenv
from pathlib import Path
import json
import os
import sys
try:
    load_dotenv()
    author=os.getenv("AUTHOR")
    if not author:
        raise ValueError("Author doesn't found")
    max_notes=os.getenv("MAX_NOTES")
    if not max_notes:
        raise ValueError("Maximum notes doesn't found")
except ValueError as e:
    print(f"Error config: {e}")
notes_path = Path("notes_app") / "notes"
notes_path.mkdir(parents=True, exist_ok=True)
existing = list(notes_path.glob("*.json"))
all_notes = len(existing)
if existing:
    ids = [json.loads(n.read_text(encoding="utf-8"))["id"] for n in existing]
    id = max(ids) + 1
else:
    id = 1
while True:
    print("=== Менеджер заметок ===\n1. Добавить заметку\n2. Показать все заметки\n3. Удалить заметку\n4. Выход")
    punkt=int(input())
    match punkt:
        case 1:
            if int(max_notes)<all_notes:
                print("Full notes! Please remove some notes!")
                sys.exit()
            title=input("Enter a title: ")
            text=input("Enter a text: ")
            file_name="note_"+str(id)+".json"
            try:
                path=Path("notes_app")/"notes"/file_name
                path.parent.mkdir(exist_ok=True)
                note={
                "id":id,
                "title":title,
                "text":text,
                "author":author
                }
                path.write_text(json.dumps(note,indent=2),encoding='utf-8')
                id+=1
                all_notes+=1
            except FileNotFoundError:
                print("File not found")
                continue
            except PermissionError:
                print("No access")
                continue
        case 2:
            path=Path("notes_app")/"notes"
            for note in path.glob("*.json"):
                try:
                    data=json.loads(note.read_text(encoding='utf-8'))
                    print(f"ID: {data["id"]}")
                    print(f"Author: {author}")
                    print(f"Title: {data["title"]}")
                    print(f"Text: {data["text"]}")
                except json.JSONDecodeError:
                    print("Crash one of the files!")
                    continue
                except PermissionError:
                    print("Not have access")
        case 3:
            id_remove=int(input("Enter a ID of note to remove: "))
            if id_remove>id or id_remove<=0:
                id_remove=int(input("Invalid ID! Please, enter a correct ID: "))
            path=Path("notes_app")/"notes"
            for note in path.glob("*.json"):
                try:
                    data=json.loads(note.read_text(encoding='utf-8'))
                    if int(data["id"])==id_remove:
                        note.unlink()
                except json.JSONDecodeError as e:
                    print(f"Error:{e}")
                except PermissionError :
                    print("Not have a permission")
        case 4:
            print("Good bye!")
            sys.exit()
        case _:
            print("Incorrect choose number!")
