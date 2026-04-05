# Run the Finance Tracker API

Follow these 4 simple steps to get the system running:

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure Environment (Optional)
If you wish to use PostgreSQL or MySQL, create a `.env` file based on `.env.example`. 
Otherwise, the system will automatically use a local `finance.db` (SQLite).

### 3. Seed Initial Data
This creates 3 test users and 20 sample transactions.
```bash
python seed_data.py
```

### 4. Start the Server
```bash
python -m uvicorn app.main:app --reload
```

---

### Accessing the API
Visit **[http://localhost:8000/docs](http://localhost:8000/docs)** in your browser once the server is running.

### Test User IDs
Pass these values in the `X-User-Id` header:
- **Admin:** `1`
- **Analyst:** `2`
- **Viewer:** `3`
