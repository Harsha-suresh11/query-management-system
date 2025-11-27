# 🚀 Quick Start Guide - Client Query Management System

## ⚡ Get Started in 3 Steps

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
streamlit run app.py
```

### Step 3: Open in Browser
The app will automatically open at: **http://localhost:8501**

---

## 👥 Test Accounts

### Pre-configured in System:
(After first run, these will be available)

**Support Account:**
- Username: `support1`
- Password: `support123`
- Role: Support

**Client Account:**
- Username: `client1`
- Password: `client123`
- Role: Client

---

## 🎯 Quick Demo Flow

### 1. Register a Client Account
1. Open the app
2. Go to "Register" tab
3. Enter:
   - Username: `testclient`
   - Password: `test123`
   - Role: **Client**
4. Click "Register"

### 2. Login as Client
1. Go to "Login" tab
2. Enter credentials
3. Click "Login"

### 3. Submit a Query
1. You'll see "Submit New Query" tab
2. Fill in:
   - Email: `test@example.com`
   - Mobile: `1234567890`
   - Heading: `Test Query`
   - Description: `This is a test query`
4. Click "Submit Query"
5. ✅ Success! Query submitted

### 4. Register Support Account
1. Logout (top-right button)
2. Go to "Register" tab
3. Enter:
   - Username: `testsupport`
   - Password: `support123`
   - Role: **Support**
4. Click "Register"

### 5. Login as Support
1. Go to "Login" tab
2. Enter support credentials
3. Click "Login"

### 6. Manage Queries (Support Dashboard)
1. View all queries
2. See performance metrics
3. Check category distribution
4. Click on a query
5. Expand "View Details & Update Status"
6. Change status to "InProgress" or "Closed"
7. Click "Update"
8. ✅ Status updated!

### 7. Export Data
1. Scroll to "Export Data" section
2. Click "Download as CSV"
3. ✅ CSV file downloaded!

---

## 📊 Pre-loaded Data

The system comes with **10 sample queries** from `queries_dataset.csv`:
- 3 Closed queries
- 2 InProgress queries
- 5 Open queries

Categories include:
- Account & Access
- Payment & Billing
- Feature Requests
- Technical Issues
- And more...

---

## 🎨 UI Features to Explore

### Client Dashboard
- ✅ Beautiful gradient header
- ✅ Easy query submission form
- ✅ Query tracking with filters
- ✅ Color-coded status badges

### Support Dashboard
- ✅ Real-time statistics (4 metrics)
- ✅ Performance analytics
- ✅ Category distribution chart
- ✅ 7-day trend line chart
- ✅ Advanced filtering (Status + Category)
- ✅ Quick status updates
- ✅ CSV export

---

## 🔧 Troubleshooting

### Port Already in Use?
```bash
streamlit run app.py --server.port 8502
```

### Can't Find CSV File?
Make sure `queries_dataset.csv` is in the same directory as `app.py`

### Module Not Found?
Reinstall dependencies:
```bash
pip install --upgrade -r requirements.txt
```

---

## 📁 Project Files

```
📦 Your Desktop Folder
 ┣ 📜 app.py                    # Main application
 ┣ 📜 harsha.py                 # Backend logic
 ┣ 📜 queries_dataset.csv       # Sample data
 ┣ 📜 requirements.txt          # Dependencies
 ┣ 📜 README.md                 # Full documentation
 ┗ 📜 PROJECT_REQUIREMENTS_FULFILLED.md
```

---

## 🎯 Next Steps

1. ✅ Test the basic flow
2. ✅ Create your own queries
3. ✅ Explore analytics dashboard
4. ✅ Try filtering and sorting
5. ✅ Export data to CSV
6. ✅ (Optional) Connect to MySQL database

---

## 📞 Need Help?

- Check `README.md` for detailed documentation
- Review `PROJECT_REQUIREMENTS_FULFILLED.md` for features list
- All code is well-commented for easy understanding

---

**Enjoy using the Client Query Management System! 🎉**
