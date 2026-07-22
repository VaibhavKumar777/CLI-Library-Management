# CLI Mini Package

## Description

A command-line application demonstrating the creation and use of a custom Python package. The package contains reusable utility modules for working with text, JSON files, and general file operations, which are imported and used by a separate CLI application.

---

## Features

- Text utility functions
  - Remove leading/trailing whitespace
  - Convert text to uppercase
  - Convert text to lowercase
  - Convert text to title case
  - Search for text within a list
- JSON utility functions
  - Load JSON files
  - Save JSON files
- File utility functions
  - Read text files
  - Save text files
  - Rename files
  - Create directories
- Interactive CLI menus demonstrating package usage

---

## Technologies

- Python
- Packages and Modules
- File Handling
- JSON
- `pathlib`
- `os`

---

## Engineering Concepts Practiced

- Creating custom Python packages
- Organizing code into reusable modules
- Importing modules across projects
- Separation of concerns
- Code reuse
- Basic API design
- Error handling
- Modular application structure

---

## Project Structure

```text
Project 6 CLI Mini Package/

├── main.py
├── mini_user.py
├── README.md
└── my_package/
    ├── __init__.py
    ├── file_utilities.py
    ├── json_utilities.py
    └── text_utilities.py
```

---

## How to Run

1. Make sure Python 3 or later is installed.
2. Open the project folder.
3. Run:

```bash
python main.py
```

---

## Skills Practiced

- Package creation
- Module design
- Importing custom packages
- Building reusable utility functions
- CLI development
- File and JSON manipulation
- Program organization

---

## Current Limitations

- Supports only basic text, file, and JSON operations.
- Utility functions provide limited error reporting.
- CLI is menu-driven and designed for learning rather than production use.
- No automated testing.
- No type hints or documentation strings.

---

## Future Improvements (Version 1.1)

- Add additional text utility functions.
- Add copy, move, and delete file operations.
- Improve exception handling.
- Add type hints.
- Add docstrings to all utility functions.
- Write unit tests for each module.

---

## What I Learned

- How Python packages differ from modules.
- How to organize reusable code into separate modules.
- How to import and use custom packages in another application.
- Why separation of concerns improves maintainability.
- How reusable utility functions reduce duplicated code.

---

## Time Taken

**Approximately 154 minutes**

---

## Author

**Vaibhav Kumar**