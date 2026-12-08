# My Python Learning Journey 🐍

Welcome to my Python learning repository. This project contains beginner-friendly Python scripts, small games, practice exercises, and examples that demonstrate key programming concepts.

## 🚀 What's Inside?

- Core Python concepts: variables, loops, conditionals, functions, and data structures.
- Practical scripts for working with files, user input, and simple applications.
- Mini-projects and games like a guessing game, calculator, Hangman, and Rock-Paper-Scissors.
- Examples using classes and object-oriented programming.
- A `numpy_learning/` folder for NumPy practice.

## 🛠️ Built With

- Python 3
- NumPy (for the `numpy_learning/` examples)
- Pygame (optional, for `pygame_games/`)

## 🎯 Goals

- Practice Python fundamentals.
- Build small, working programs.
- Learn how to organize code and use basic object-oriented design.
- Get comfortable with NumPy arrays and indexing.

## 📁 Repository Contents

### Python basics
- `app.py`, `app2.py`, `app3.py`, `app4.py` - variables, strings, math functions, and user input
- `lists.py`, `lists2.py`, `lists3.py`, `lists_nestedloops.py` - list operations and nested loops
- `tuples.py`, `dictionary.py` - tuples and dictionaries
- `functions.py`, `returnstatement.py`, `exponent_function.py` - functions and return values
- `forloop.py`, `try_except.py` - loops and error handling
- `one.py`, `two.py` - grading and average-score exercises
- `modules.py` - importing a module

### Games and small apps
- `calculator.py`, `calculator2.py` - calculator programs
- `guessing.py`, `number_guessing_game.py` - number guessing games
- `hangman.py`, `rock_paper_scissors.py` - text games
- `quiz.py`, `question.py` - a multiple-choice quiz
- `madlibs.py`, `temperature.py`, `translator.py` - small input/output exercises

### Object-oriented programming
- `chef.py`, `ChineseChef.py` - classes and inheritance
- `Student.py`, `object.py`, `objectfunction.py`, `inheritance.py` - objects, methods, and inheritance

### Files and data
- `reading_files.py` - reading text files
- `employees` - sample employee data
- `pygame_games/` - Pygame games (currently `game1.py`, a small 2D movement-and-collision demo)

### NumPy practice
- `numpy_learning/app.py` - creating an array and randomly selecting items with NumPy's `Generator`

## 📖 What I Learned

- **Control Flow:** `if`, `else`, and `elif` statements used to make decisions.
- **Loops:** `for` and `while` loops for repeating tasks.
- **Data Structures:** Working with lists, dictionaries, and tuples.
- **Functions:** Writing reusable code blocks and returning values.
- **File Handling:** Reading from and writing to text files.
- **Classes and Objects:** Creating classes and using inheritance.
- **NumPy:** Creating arrays and making random selections with `np.random.default_rng()`.

## ⚙️ How to Run

1. Install Python 3 if it is not already installed.
2. Open this folder in your editor or terminal.
3. Install the optional dependencies (NumPy and Pygame) if you want to run those examples:
   ```bash
   pip install -r requirements.txt
   ```
4. Run a script with:
   ```bash
   python script_name.py
   ```
   On Windows, if `python` is not on your `PATH`, use the Python launcher instead:
   ```bash
   py script_name.py
   ```
5. For example:
   ```bash
   py guessing.py
   ```
6. Run file-reading examples from the repository root so `employees` can be found:
   ```bash
   py reading_files.py
   ```
7. Interactive programs guard their entry point with `if __name__ == "__main__":`, so they only run when executed directly and are safe to import from other scripts.

## 💡 Tips

- Try modifying input prompts and game logic to make the programs your own.
- Use the terminal to run files and experiment with different scripts.
