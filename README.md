# Clipboard Saver 📝

**Clipboard Saver** is a lightweight Windows application that automatically monitors your clipboard and saves any new text you copy into daily log files. It comes with a modern GUI built with `customtkinter` and provides a list of saved files with the ability to open them easily.  

This app is standalone — users do **not** need to have Python installed to run it, as the executable is bundled in the `app` folder.

---

## Features

- ✅ Automatically monitor clipboard for new text
- ✅ Save copied text into daily text files (`words_YYYY-MM-DD.txt`)
- ✅ Avoid saving duplicate entries in the same file
- ✅ Modern GUI using **CustomTkinter**
- ✅ Start/Stop monitoring from the interface
- ✅ View saved files directly from the app
- ✅ Open any saved file with one click

---

## Folder Structure

```
ClipboardSaver/
│
├─ app/                  # Extracted folder with the executable
│   ├─ ClipboardSaver.exe
│   ├─ app.rar           # Extracted app files
│   └─ _internal/
├─ media/
│   ├─ gui.png           # Screenshot of application
│   └─ icon.ico
│
├─ main.py               # Python source code (for development)
├─ requirements.txt      # Dependencies for development
└─ README.md             # This file
```

> Users can extract the `app` folder anywhere on their computer and run `ClipboardSaver.exe` directly. All saved text files will be stored inside `saved_texts` within the app folder.

---

## Installation

1. Download the repository.
2. Extract the `app` folder to any location on your PC.
3. Run `ClipboardSaver.exe`.

> ⚠️ No Python installation is required for running the executable.

---

## Development Setup

If you want to run or modify the Python source code:

1. Clone the repo and navigate into it:
   ```bash
   git clone https://github.com/rfluj/save-clipboard.git
   cd ClipboardSaver
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate   # On Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:
   ```bash
   python main.py
   ```

---

## Dependencies

All dependencies are listed in `requirements.txt`:

```
customtkinter
darkdetect
packaging
pyperclip
```

---

## Usage

1. Launch the app.
2. Click **Start** to begin monitoring the clipboard.
3. Copy any text from any program.
4. The copied text will be automatically saved into a daily file inside `saved_texts`.
5. Click **Stop** to pause monitoring.
6. Use the file list to view and open previously saved files.

---

## License

This project is open-source and available under the rfluj License.

---

## Screenshots

![Clipboard Saver GUI](media/gui.png)

---

## Notes

- Designed for Windows.
- Avoids saving duplicate clipboard entries.
- Works without Python installation when using the `.exe`.
