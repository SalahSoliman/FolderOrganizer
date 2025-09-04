# 📂 Smart File Organizer

A simple Python script that automatically organizes files in a folder (like `Downloads`) into subfolders such as **Images**, **Videos**, **Documents**, **Music**, **Archives**, and **Others**.  
It also handles **duplicate filenames** by adding a suffix (`_1`, `_2`, ...).  

---

## ✅ Features
- Automatically sorts files by type
- Creates subfolders if they don’t exist
- Handles duplicates safely
- Easy to customize (add your own categories & extensions)

---

## 🛠️ Requirements
- Python 3.7+
- (Optional) [`watchdog`](https://pypi.org/project/watchdog/) if you want **real-time background organization**

Install dependencies (only needed if you plan to use `watchdog`):

```bash
pip install -r requirements.txt