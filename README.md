# 📋 Client Query Management System

A real-time web-based system for managing client queries and support tickets. Built with **Python**, **Streamlit**, and supports both in-memory and **MySQL** databases.

## 🎯 Project Overview

The Client Query Management System provides an efficient interface for:
- **Clients** to submit and track queries in real-time
- **Support teams** to manage, update, and resolve queries
- **Analytics** to monitor service efficiency and customer satisfaction

### Business Use Cases
1. **Query Submission Interface** - Allow clients to submit new queries in real-time
2. **Query Tracking Dashboard** - Enable support teams to monitor and manage open/closed queries
3. **Service Efficiency** - Measure how quickly support queries are resolved
4. **Customer Satisfaction** - Faster query response leads to improved satisfaction
5. **Support Load Monitoring** - Identify the most common types of queries and backlogs

---

## 🏗️ System Architecture

### Database Schema

#### Users Table
```sql
CREATE TABLE users (
    username VARCHAR(100) PRIMARY KEY,
    hashed_password VARCHAR(256) NOT NULL,
    role VARCHAR(10) NOT NULL  -- 'Client' or 'Support'
);
```

#### Queries Table
```sql
CREATE TABLE queries (
    query_id INT PRIMARY KEY AUTO_INCREMENT,
    mail_id VARCHAR(100) NOT NULL,
    mobile_number VARCHAR(15),
    query_heading VARCHAR(255) NOT NULL,
    query_description TEXT NOT NULL,
    status VARCHAR(10) DEFAULT 'Open',  -- 'Open', 'InProgress', 'Closed'
    query_created_time DATETIME NOT NULL,
    query_closed_time DATETIME NULL
);
```

---

## 🚀 Features

### 🔐 Authentication System
- **Secure Login** with SHA-256 password hashing
- **Role-based Access Control** (Client/Support)
- **User Registration** with validation

### 👤 Client Dashboard
- Submit new queries with:
  - Email ID
  - Mobile Number (optional)
  - Query Heading
  - Detailed Description
- Auto-categorization of queries
- View all submitted queries
- Filter by email and status
- Track query status in real-time

### 🛠️ Support Dashboard
- View and manage all queries
- **Performance Metrics**:
  - Average resolution time
  - Fastest/slowest resolution
  - Total resolved queries
- **Query Analytics**:
  - Category distribution chart
  - 7-day query trends
  - Status distribution
- **Advanced Filtering**:
  - By email
  - By status (Open/InProgress/Closed)
  - By category
- **Sorting Options**:
  - Newest first
  - Oldest first
  - By Query ID
- Update query status
- Export queries to CSV

### 📊 Query Categories
Automatic categorization based on keywords:
- Account & Access
- Payment & Billing
- Feature Request
- Technical Issue
- Subscription
- Data Management
- Integration
- General Query

---

## 📁 Project Structure

```
client-query-management/
│
├── harsha.py                  # Backend logic & database operations
├── app.py                     # Streamlit frontend application
├── queries_dataset.csv        # Initial dataset with sample queries
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── .streamlit/
    └── config.toml            # Streamlit configuration
```

---

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone <your-repository-url>
cd client-query-management
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

---

## 📖 Usage Guide

### For Clients

1. **Register an Account**
   - Click on "Register" tab
   - Enter username, password, and select "Client" role
   - Click "Register"

2. **Login**
   - Enter your credentials
   - Click "Login"

3. **Submit a Query**
   - Go to "Submit New Query" tab
   - Fill in:
     - Email address (required)
     - Mobile number (optional)
     - Query heading (required)
     - Query description (required)
   - Click "Submit Query"

4. **Track Your Queries**
   - Go to "My Queries" tab
   - Filter by email or status
   - Expand queries to see full details

### For Support Teams

1. **Register/Login as Support**
   - Register with "Support" role
   - Login with credentials

2. **View Dashboard**
   - See real-time statistics
   - View performance metrics
   - Analyze query trends

3. **Manage Queries**
   - Use filters to find specific queries
   - Click "View Details & Update Status"
   - Change query status:
     - **Open** → New query
     - **InProgress** → Being worked on
     - **Closed** → Resolved
   - Click "Update" to save changes

4. **Export Data**
   - Scroll to "Export Data" section
   - Click "Download as CSV"
   - Get filtered queries in CSV format

---

## 🔧 Technical Details

### Technologies Used
- **Language**: Python 3.x
- **Database**: MySQL / In-memory (Python dictionaries)
- **Frontend**: Streamlit
- **Libraries**:
  - `pandas` - Data manipulation
  - `streamlit` - Web UI framework
  - `mysql-connector-python` - MySQL database connector
  - `hashlib` - Password hashing

### Security Features
- Password hashing using SHA-256
- No plain-text password storage
- Role-based access control
- Session management

### Data Flow
1. **CSV Dataset** → Loaded on startup
2. **Client Submission** → Stored in database
3. **Support Updates** → Real-time status changes
4. **Analytics** → Generated from live data

---

## 📊 CSV Dataset Format

The system loads initial data from `queries_dataset.csv`:

```csv
query_id,mail_id,mobile_number,query_heading,query_description,status,query_created_time,query_closed_time
1,john.doe@example.com,9876543210,Login Issue,Unable to login...,Closed,2025-11-20 10:30:00,2025-11-20 14:45:00
2,sarah.smith@example.com,9123456789,Payment Failed,Transaction failed...,Open,2025-11-22 09:15:00,
```

---

## 🎨 UI Features

### Color-Coded Status
- 🔴 **Open** - Red badge
- 🟡 **InProgress** - Yellow badge
- 🟢 **Closed** - Green badge

### Responsive Design
- Mobile-friendly interface
- Expandable query cards
- Clean, modern UI with gradient headers

---

## 📈 Performance Metrics

The system tracks:
1. **Average Resolution Time** - How long it takes to close queries
2. **Fastest Resolution** - Quickest query closure
3. **Slowest Resolution** - Longest query duration
4. **Category Distribution** - Most common query types
5. **Daily Trends** - Query submission patterns

---

## 🔄 Database Migration (MySQL)

To use MySQL instead of in-memory storage:

1. Install MySQL server
2. Create database:
   ```sql
   CREATE DATABASE IF NOT EXISTS client_query_db;
   USE client_query_db;
   ```

3. Create tables (see schema above)

4. Update connection in `harsha.py`:
   ```python
   DB_CONFIG = {
       "host": "localhost",
       "user": "your_username",
       "password": "your_password",
       "database": "client_query_db"
   }
   ```

---

## 🤝 Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

---

## 📝 Project Evaluation

### ✅ Completed Requirements
- [x] Maintainable, well-commented code
- [x] Portable across environments
- [x] Public GitHub repository
- [x] Well-documented README
- [x] Streamlit UI with forms and tables
- [x] Uses datetime and proper SQL querying
- [x] Password hashing (SHA-256)
- [x] Role-based authentication
- [x] Real-time query submission
- [x] Query status management
- [x] Performance metrics
- [x] CSV data loading
- [x] Export to CSV functionality

---

## 📞 Support

For issues or questions:
- Open an issue on GitHub
- Contact: [Your Contact Info]

---

## 📄 License

This project is open-source and available under the MIT License.

---

## 🙏 Acknowledgments

Built as part of a database management and web development project to demonstrate:
- Database design and SQL operations
- Python backend development
- Web UI development with Streamlit
- Real-time data management
- Analytics and reporting

---

**Made with ❤️ using Python, Streamlit, and MySQL**
