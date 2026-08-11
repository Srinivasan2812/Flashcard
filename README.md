# Flash Card Learning App

A Python-based desktop application built with `Tkinter` to help you learn languages using flash cards. This project currently supports **French** and **Hindi**.

## Features
- **Flash Cards**: Displays a word in the foreign language, then flips to reveal the English translation after 3 seconds.
- **Progress Tracking**: If you mark a word as "Known" (using the right checkmark button), the word is removed from your active learning list.
- **Persistent Storage**: Uses CSV files via `pandas` to keep track of words you still need to learn. Progress is saved locally.
- **Multi-language Support**: Separate scripts are provided to learn French (`Frenchmain.py`) or Hindi (`Hindimain.py`).

## Prerequisites
You need to have Python installed on your machine. You will also need the following Python libraries:
- `tkinter` (Usually comes pre-installed with Python)
- `pandas`

To install the required libraries, run:
```bash
pip install pandas
```

## Getting Started

1. **Clone the repository** (or download the files).
2. **Run the App**:
   - To learn **French**, execute:
     ```bash
     python Frenchmain.py
     ```
   - To learn **Hindi**, execute:
     ```bash
     python Hindimain.py
     ```
3. **Using the App**:
   - Wait for the card to flip to see the translation.
   - Click the **❌ (Wrong)** button if you didn't know the word.
   - Click the **✅ (Right)** button if you knew the word. This will remove it from your learning list.

## Project Structure
- `Frenchmain.py`: Main script for the French flash card app.
- `Hindimain.py`: Main script for the Hindi flash card app.
- `data/`: Contains the initial vocabulary CSV files and user progress CSVs.
- `images/`: Contains the UI assets (card front/back, buttons).

## Contributing
Feel free to open issues or submit pull requests for any bug fixes or new features.
