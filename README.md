# 🔗 Blockchain Notes App

A secure Flask web application that stores notes in an SQLite database and tracks each note's creation on a simple blockchain for integrity verification.

## ✨ Features

- 📝 Create and view notes with title and content
- 🔗 Blockchain tracking for all note creations
- 🎨 Modern, responsive UI with gradient design
- 💾 SQLite database for persistent storage
- 🔐 SHA-256 hash verification for blockchain integrity
- 📱 Mobile-friendly interface

## 🗂️ Project Structure

```
bloockchain/
│
├── app.py                 # Flask backend with routes
├── blockchain.py          # Blockchain and Block classes
├── init_db.py            # Database initialization script
├── requirements.txt      # Python dependencies
├── notes.db             # SQLite database (auto-created)
│
├── templates/
│   ├── index.html       # Home page with notes
│   └── blockchain.html  # Blockchain viewer
│
└── static/
    └── style.css        # Modern styling
```

## 🚀 Quick Start

### 1. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 2. Initialize Database

```powershell
python init_db.py
```

### 3. Run the Application

```powershell
python app.py
```

### 4. Open Your Browser

Navigate to: **http://127.0.0.1:5000**

## 📖 Usage

### Creating Notes

1. Go to the home page (http://127.0.0.1:5000)
2. Enter a note title and content
3. Click "Add Note"
4. The note is saved to the database and added to the blockchain

### Viewing the Blockchain

1. Click "🔗 View Blockchain" on the home page
2. See all blocks with:
   - Block index
   - Note data
   - SHA-256 hash
   - Previous block hash
   - Timestamp

## 🏗️ How It Works

### Blockchain Implementation

Each note creation triggers:
1. **Database Storage**: Note saved in SQLite
2. **Block Creation**: New block with:
   - Index (sequential)
   - Timestamp
   - Note data (title, content, creation time)
   - Previous block's hash
   - Current block's SHA-256 hash

### Hash Calculation

```python
block_data = f"{index}{timestamp}{data}{previous_hash}"
hash = sha256(block_data.encode()).hexdigest()
```

This creates an immutable chain where each block references the previous one.

## 🎨 Tech Stack

- **Backend**: Flask 3.0.0
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3
- **Cryptography**: hashlib (SHA-256)
- **Fonts**: Google Fonts (Poppins)

## 📱 Screenshots

### Home Page
- Modern gradient background (blue → purple)
- Note creation form
- Grid display of all notes
- Responsive card design

### Blockchain Page
- Sequential block display
- Hash visualization
- Genesis block badge
- Detailed block information

## 🔒 Security Features

- SHA-256 cryptographic hashing
- Immutable blockchain structure
- SQL injection protection (parameterized queries)
- Timestamp verification

## 🛠️ Development

### Database Schema

```sql
CREATE TABLE notes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    content TEXT NOT NULL,
    created_at TEXT NOT NULL
)
```

### API Routes

- `GET /` - Display all notes
- `POST /add` - Create new note
- `GET /blockchain` - View blockchain

## 🚧 Future Enhancements

- [ ] Note search functionality
- [ ] Blockchain validation checker
- [ ] Export blockchain to JSON
- [ ] Dark/light mode toggle
- [ ] User authentication
- [ ] Note editing and deletion
- [ ] Blockchain mining simulation
- [ ] Network difficulty adjustment

## 📝 Notes

- This is a **demonstration project** showing blockchain concepts
- Not intended for production use without additional security measures
- Uses a simplified blockchain (no proof-of-work or network consensus)
- Genesis block is automatically created on first run

## 🤝 Contributing

Feel free to fork this project and add your own features!

## 📄 License

This project is open source and available for educational purposes.

---

**Built with ❤️ using Flask and Python**
