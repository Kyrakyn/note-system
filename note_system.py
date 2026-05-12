import datetime
import json
class Note:
    """
    This class creates a new note.
    The note will contain an ID, hierarchy, a title, a body, a completion status and a timestamp.
    """
    def __init__(self, note_id, parent_id, title, body, is_complete=False, timestamp=None):
        self.id = note_id
        self.parent_id = parent_id
        self.title = title
        self.body = body
        self.is_complete = is_complete
        if timestamp == None:
            self.timestamp = datetime.datetime.now().isoformat()
        else:
            self.timestamp = timestamp
    def to_dict(self):
        """
        This function turns a note into a dictionary
        """
        store_notes = {
            "id": self.id,
            "parent_id": self.parent_id,
            "title": self.title,
            "body": self.body,
            "is_complete": self.is_complete,
            "timestamp": self.timestamp
        }
        return store_notes
    @classmethod
    def from_dict(cls, data):
        """
        This function turns a dictionary into a Note
        """
        return cls(data["id"], data["parent_id"], data["title"], data["body"], data["is_complete"], data["timestamp"])
def save_file(notes_list, next_id):
    """
    This function saves all notes to a notes file.

    Args:
        notes_list (list): A list of Note objects to search.
        next_id (int): An integer to know what the ID of the next unused note is.

    Returns:
        None.
    """
    all_notes = []
    for note in notes_list:
        all_notes.append(note.to_dict())
    data = {"notes": all_notes, "next_id": next_id}
    with open("notes.json", "w") as file:
        json.dump(data, file)
def load_file():
    """
    This function loads a notes file.

    If the file does not exist, return default empty list and next_id = 1.

    Returns: 
        (list, int): A list of Note objects and an integer that tells what the ID of the next unused note is.
    """
    try:
        with open("notes.json", "r") as file:
            data = json.load(file)
            next_id = data["next_id"]
            all_notes = data["notes"]
            notes_list = []
            for content in all_notes:
                note = Note.from_dict(content)
                notes_list.append(note)
            return notes_list, next_id
    except FileNotFoundError:
        return [], 1
def collector_of_id(fresh_list, notes_list, note_id):
    """
    Collects all IDs that need to be deleted.

    This function modifies fresh_list in place.

    Args:
        fresh_list (list): A list of IDs to delete.
        notes_list (list): A list of notes objects to search.
        note_id (int): The ID number of the note to be deleted.
    
    Returns:
        None.
    """
    parent_note = find_note_by_id(notes_list, note_id)
    fresh_list.append(parent_note.id)
    for number in range(len(notes_list)):
            if notes_list[number].parent_id == note_id:
                note_to_find = notes_list[number].id
                collector_of_id(fresh_list, notes_list, note_to_find)
    return 
def mark_parent_to_descendant_as_complete(notes_list, note_id):
    """
    Marks the parent and all of its descendants as complete.

    This function will get a Note object and check to see if it has any note attached to it. If it does, recursion happens until there are no more attachments.

    Args:
        notes_list (list): A list of notes objects to search and compare.
        note_id (int): The ID number of the note to be marked as complete.

    Returns:
        None.
    """
    parent_note = find_note_by_id(notes_list, note_id)
    parent_note.is_complete = True
    for number in range(len(notes_list)):
            if notes_list[number].parent_id == note_id:
                notes_list[number].is_complete = True
                note_to_find = notes_list[number].id
                mark_parent_to_descendant_as_complete(notes_list, note_to_find)
    return 
def display_note(note):
    """
    Displays a single note.

    Args:
        note (Note): A Note object to have its info displayed.
    Returns:
        None.
    """
    print("---------")
    print(f'ID[{note.id}] - {note.title}\n')
    print(f'Location in hierarchy - [{note.parent_id}]')
    print(f'{note.body}\n')
    if note.is_complete == False:
        print("Status - Pending\n")
    else:
        print("Status - Complete\n")
    print(f'{note.timestamp}\n')
    print("---------")
def find_note_by_id(notes_list, note_id):
    """
    Traverses a list of Note objects to find a specific note.

    Args:
        notes_list (list): A list of Note objects to be searched.
        note_id (int): The ID number of the Note to be searched.

    Returns:
        Note or None: A note object with matching ID, or None if not found.
    """
    for number in range(len(notes_list)):
        if notes_list[number].id == note_id:
            return notes_list[number]
    return None
def add_note(notes_list, next_id, title, body, parent_id=None):
    """
    Adds a note to a list.

    Args:
        notes_list (list): A list of Note objects which new note will be appended to.
        next_id (int): The next available unique ID to be used.
        title (str): The title of a new note.
        body (str): The description of a new note.
        parent_id (int): The ID of the parent note, or None if the ID is top-level.

    Returns:
        int: The next available unused ID after the new note has been added.
    """
    new_note = Note(next_id, parent_id, title, body)
    notes_list.append(new_note)
    return next_id + 1
def list_all_notes(notes_list):
    """
    Displays all notes from a list.

    Args:
        notes_list (list): A list of notes to be displayed.
    
    Returns:
        None.
    """
    if not notes_list:
        print("You don't have any notes.\n")
    else:
        for number in range(len(notes_list)):
            display_note(notes_list[number])
def edit_a_note(notes_list, next_id):
    """
    This function edits a title and/or a body of a note.

    Args:
        notes_list (list): A list of notes to be displayed and searched.
        next_id (int): The next unused Note's ID.
    
    Returns:
        None.
    """
    list_all_notes(notes_list)
    id_found = False
    while id_found != True:
        id_number = int(input("Please select the ID number of the note you would like to edit.\n"))
        note = find_note_by_id(notes_list, id_number)
        if note == None:
            print("Note not found, please input a valid ID.\n")
        else:
            id_found = True
            print("Select an option to change.\n")
            print("[T] - Title\n")
            print("[B] - Body\n")
            print("[Q] - Quit")
            option_of_choice = None
            while option_of_choice != 'q':
                option_of_choice = input('Choice: ')
                option_of_choice = option_of_choice.lower()
                if option_of_choice == 't':
                    new_title = input("Enter your new title: ")
                    note.title = new_title
                    print("Title updated\n")
                    save_file(notes_list, next_id)
                elif option_of_choice == 'b':
                    new_body = input("Enter your new body: ")
                    note.body = new_body
                    print("Body updated\n")
                    save_file(notes_list, next_id)
                elif option_of_choice == 'q':
                    print("Edit finished.\n")
                else:
                    print("Please enter a valid value.\n")
def mark_note_complete(notes_list, next_id):
    """
    This function marks a note as complete. If the note has descendants, all of them are also marked as complete.

    Args:
        notes_list (list): A list to be displayed and searched.
        next_id (int): The next unused Note's ID.

    Returns:
        None.
    """
    list_all_notes(notes_list)
    print("If you mark a parent note, all descendants will also be marked as complete. Beware!\n")
    id_found = False
    while id_found != True:
        id_number = int(input("Please select the ID number of the note you would like to mark as complete.\n"))
        note = find_note_by_id(notes_list, id_number)
        if note == None:
            print("Note not found, please input a valid ID.\n")
        else:
            id_found = True
            mark_parent_to_descendant_as_complete(notes_list, id_number)
            print("Note(s) marked as complete.\n")
            save_file(notes_list, next_id)
            return
def delete_note(notes_list, next_id):
    """
    This function deletes a note and its descendants from a list.

    Args:
        notes_list (list): A list of notes to be displayed and searched.
        next_id (int): The next unused note's ID.

    Returns:
        None.
    """
    answer = ''
    while answer != 'y' and answer != 'n':
        answer = input("Are you sure you want to do this?\nThis will delete a note and all of its nested notes.\nDo you wish to proceed?[Y]/[N]: ")
        if answer == 'n':
            return
        elif answer == 'y':
            list_all_notes(notes_list)
            id_found = False
            while id_found != True:
                id_number = int(input("Please select the ID number of the note you would like to delete.\n"))
                note = find_note_by_id(notes_list, id_number)
                if note == None:
                    print("Note not found, please input a valid ID.\n")
                else:
                    id_found = True
                    container_of_deletable_ids = []
                    collector_of_id(container_of_deletable_ids, notes_list, id_number)
                    filtered_notes = []
                    for i in range(len(notes_list)):
                        vip_room = True
                        for j in range(len(container_of_deletable_ids)):
                            if notes_list[i].id == container_of_deletable_ids[j]:
                                vip_room = False
                        if vip_room == True:
                            filtered_notes.append(notes_list[i])
                    notes_list.clear()
                    notes_list.extend(filtered_notes)
                    save_file(notes_list, next_id)
                    return
        else:
            print("Please input a valid answer.\n")
def print_intro():
    print("How may I help you today?\n")
def print_menu():
    print("[1] - Add note\n[2] - List all notes\n[3] - Edit a note\n[4] - Mark a note as complete\n[5] - Delete a note.\n[6] - Quit\n")
def main():
    """
    This function runs the file's program.

    Returns:
        None.
    """
    notes_list, next_id = load_file()
    print_intro()
    print_menu()
    option = None
    while option != '6':
        option = input("Please use the numbers. ")
        if option == '1':
            title = input("What is the title?\n")
            body = input("What is the note?\n")
            answer = ''
            if notes_list == []:
                next_id = add_note(notes_list, next_id, title, body)
                print("Note added.\n")
            else:
                while answer != 'y' and answer != 'n':
                    answer = input("Do you want to connect this note to another note?(This note will become a child if yes.)['Y']['N']")
                    answer = answer.lower()
                    if answer == 'n':
                        next_id = add_note(notes_list, next_id, title, body)
                        print("Note added.\n")
                    elif answer == 'y':
                        list_all_notes(notes_list)
                        lock = True
                        while lock != False:
                            ID = int(input("Input the ID of the main note.\n"))
                            for note in notes_list:
                                if note.id == ID:
                                    lock = False
                            if lock == True:
                                print("Please input a valid ID.\n")
                        next_id = add_note(notes_list, next_id, title, body, ID)
                        print("Note added.\n")
            save_file(notes_list, next_id)
        elif option == '2':
            list_all_notes(notes_list)
        elif option == '3':
            edit_a_note(notes_list, next_id)
        elif option == '4':
            mark_note_complete(notes_list, next_id)
        elif option == '5':
            delete_note(notes_list, next_id)
        elif option == '6':
            print("See you next time.\n")
            break
        else:
            print("Please input a valid value.\n")
    save_file(notes_list, next_id)
if __name__ == "__main__":
    main()