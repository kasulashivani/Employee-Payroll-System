## 🚀 Installation & Setup

### Method 1: Using Run Script (Recommended)

1. **Create the project directory:**
```bash
mkdir employee_paylist
cd employee_paylist
```

2. **Copy all files to the directory**

3. **Run the setup script:**
```bash
# On Windows:
run.bat

# On Linux/Mac:
chmod +x run.sh
./run.sh
```

### Method 2: Manual Setup

1. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Setup MySQL database:**
```bash
mysql -u root -p < database.sql
```

4. **Configure environment variables:**
   - Edit `.env` file with your MySQL credentials

5. **Run the application:**
```bash
python app.py
```

6. **Access the application:**
   - Open browser: http://localhost:5000