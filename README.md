# Note System for Family Business

Our business was having trouble managing bookkeeping. I'm responsible for manually bookkeeping; however, I don't work everyday. This leads to incomes and expenses from previous days that I don't know anything about. What is it? What description should I put? Those questions and some others could only be answered either by asking directly or using sticky notes. Both are problematic and time consuming. Therefore, I've decided to make a simple note app that allows you to add, list, edit and delete notes, marking them as complete when finished. This approach saves time and allows recall to be easier.

## Features

- Add notes and nest notes under existing notes to create a hierarchy.
- List all notes, displaying the title, body, completion status, and timestamp.
- Edit a note's title or body.
- Mark a note as complete. Marking a note as complete will also mark all of its descendants as complete as well.
- Delete a note. Deleting a note will also delete all of its descendants.
- Utilizes persistence using JSON.

## How to Run

This program requires Python 3. No external libraries are necessary. Please run the command python note_system.py in your terminal from the same folder as the script. The first run will create a notes.json file.

## How to Use

In order to use this program, you must use numbers to select a given option.

1. Add note - Enter a title and a body. If there are already notes in the system, you are allowed to attach the new note as a child of an existing note.
2. List all notes - All notes will be displayed. Each will print their ID, parent ID, title, body, completion status and timestamp.
3. Edit a note - Enter the ID of the note you'd like to edit. Edit a note's title or body.
4. Mark a note as complete - Enter the ID of the note you'd like to mark as complete. If the note is a parent, all of its descendants will also be marked as complete.
5. Delete a note - You must first confirm that wish to delete a note. Enter the ID of the note you'd like to delete. The note and all of its descendants will be deleted. Use with caution.
6. Quit - Exits the program.

## Limitations

- This program was made for single-user use. If multiple users use this program simultaneously, the JSON file could become corrupt.
- Note IDs are never reused. This can lead to gaps in the numbering.
- Some parts of the program convert the input to an int. If a user enters an alpha value, the program will crash. I will soon address this issue.

## Author and Date

Andre Luis Tavares da Silva Junior - May 2026