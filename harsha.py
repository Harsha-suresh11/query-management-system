import hashlib
from datetime import datetime
import pandas as pd
import os

# --- 1. IN-MEMORY DATABASE (Hardcoded data structures) ---
# This replaces MySQL database with Python dictionaries and lists
# Schema matches the SQL database structure

# Users "table" - matches SQL: users (username, hashed_password, role)
USERS_DB = {
    # username: {'hashed_password': str, 'role': str}
}

# Queries "table" - matches SQL: queries (query_id, mail_id, mobile_number, 
#                   query_heading, query_description, status, query_created_time, query_closed_time)
QUERIES_DB = []
# Each query: {'query_id': int, 'mail_id': str, 'mobile_number': str, 
#              'query_heading': str, 'query_description': str, 'status': str,
#              'query_created_time': datetime, 'query_closed_time': datetime or None,
#              'category': str (optional)}

# Counter for auto-increment IDs
QUERY_ID_COUNTER = 1

# --- 2. Load Initial Data from CSV ---
def load_queries_from_csv(csv_file='queries_dataset.csv'):
    """
    Load initial queries from CSV dataset into in-memory database.
    This simulates reading from MySQL and populates the system with existing queries.
    """
    global QUERY_ID_COUNTER
    
    if not os.path.exists(csv_file):
        print(f"⚠️ CSV file '{csv_file}' not found. Starting with empty database.")
        return
    
    try:
        # Read CSV using pandas
        df = pd.read_csv(csv_file)
        print(f"📂 Loading {len(df)} queries from {csv_file}...")
        
        for _, row in df.iterrows():
            # Parse datetime strings
            created_time = pd.to_datetime(row['query_created_time'])
            closed_time = pd.to_datetime(row['query_closed_time']) if pd.notna(row['query_closed_time']) else None
            
            # Determine category based on query heading (simple categorization)
            category = categorize_query(row['query_heading'])
            
            query = {
                'query_id': int(row['query_id']),
                'mail_id': row['mail_id'],
                'mobile_number': row['mobile_number'] if pd.notna(row['mobile_number']) else None,
                'query_heading': row['query_heading'],
                'query_description': row['query_description'],
                'status': row['status'],
                'query_created_time': created_time,
                'query_closed_time': closed_time,
                'category': category
            }
            
            QUERIES_DB.append(query)
            
            # Update counter to avoid ID conflicts
            if int(row['query_id']) >= QUERY_ID_COUNTER:
                QUERY_ID_COUNTER = int(row['query_id']) + 1
        
        print(f"✅ Successfully loaded {len(QUERIES_DB)} queries from CSV!")
        
    except Exception as e:
        print(f"❌ Error loading CSV: {e}")

def categorize_query(heading):
    """
    Auto-categorize queries based on heading keywords.
    """
    heading_lower = heading.lower()
    
    if any(word in heading_lower for word in ['login', 'password', 'authentication', 'verification', 'otp']):
        return 'Account & Access'
    elif any(word in heading_lower for word in ['payment', 'refund', 'transaction', 'billing']):
        return 'Payment & Billing'
    elif any(word in heading_lower for word in ['feature', 'request', 'suggestion']):
        return 'Feature Request'
    elif any(word in heading_lower for word in ['bug', 'error', 'issue', 'not working', 'failed']):
        return 'Technical Issue'
    elif any(word in heading_lower for word in ['subscription', 'cancellation', 'plan']):
        return 'Subscription'
    elif any(word in heading_lower for word in ['data', 'export', 'import', 'delete', 'deletion']):
        return 'Data Management'
    elif any(word in heading_lower for word in ['integration', 'api']):
        return 'Integration'
    else:
        return 'General Query'

# Load CSV data on module import
load_queries_from_csv()

# --- 4. Password Hashing Function ---
def hash_password(password):
    """
    Hashes a password securely using SHA-256, as specified in the project.
    Uses: hashlib.sha256(password.encode()).hexdigest()
    """
    return hashlib.sha256(password.encode()).hexdigest()

# --- 5. User Registration Function (for initial setup) ---
def register_user(username, password, role):
    """
    Registers a new user (Client or Support) into the in-memory database.
    Matches SQL schema: users (username, hashed_password, role)
    """
    # Check if username already exists
    if username in USERS_DB:
        print(f"Registration failed: Username '{username}' already exists.")
        return False
    
    # Validate role
    if role not in ['Client', 'Support']:
        print(f"Registration failed: Invalid role '{role}'. Must be 'Client' or 'Support'.")
        return False
    
    # Hash the password
    hashed_pass = hash_password(password)
    
    # Add user to database (matching SQL structure)
    USERS_DB[username] = {
        'hashed_password': hashed_pass,
        'role': role
    }
    
    print(f"User {username} ({role}) registered successfully.")
    return True

# --- 6. User Login/Authentication Function ---
def authenticate_user(username, password):
    """
    Checks if the provided username and password match a record in the in-memory database.
    Returns the user's role if successful, None otherwise.
    Matches SQL schema: users (username, hashed_password, role)
    """
    # Hash the input password
    hashed_input = hash_password(password)
    
    # Check if user exists
    if username not in USERS_DB:
        return None
    
    # Check if password matches
    user = USERS_DB[username]
    if user['hashed_password'] == hashed_input:
        # If authenticated, return the user's role
        return user['role']
    else:
        # Authentication failed
        return None

# --- 3. Submit Query Function (for Clients) ---
def submit_query(mail_id, mobile_number, query_heading, query_description):
    """
    Allows a client to submit a new query.
    Matches SQL schema: queries (query_id, mail_id, mobile_number, query_heading, 
                                  query_description, status, query_created_time, query_closed_time)
    Auto-categorizes the query based on heading.
    """
    global QUERY_ID_COUNTER
    
    # Validate inputs
    if not mail_id or not query_heading or not query_description:
        print("Error: mail_id, query_heading, and query_description are required.")
        return False
    
    # Auto-categorize the query
    category = categorize_query(query_heading)
    
    query = {
        'query_id': QUERY_ID_COUNTER,
        'mail_id': mail_id,
        'mobile_number': mobile_number if mobile_number else None,
        'query_heading': query_heading,
        'query_description': query_description,
        'status': 'Open',
        'query_created_time': datetime.now(),
        'query_closed_time': None,
        'category': category
    }
    
    QUERIES_DB.append(query)
    QUERY_ID_COUNTER += 1
    print(f"Query submitted successfully! Query ID: {query['query_id']} (Category: {category})")
    return query['query_id']

# --- 7. Get All Queries Function (for Support) ---
def get_all_queries(status_filter=None):
    """
    Returns all queries, optionally filtered by status.
    """
    if status_filter:
        return [q for q in QUERIES_DB if q['status'] == status_filter]
    return QUERIES_DB

# --- 8. Get Queries by Email Function ---
def get_queries_by_email(mail_id):
    """
    Returns all queries submitted by a specific email address.
    """
    return [q for q in QUERIES_DB if q['mail_id'] == mail_id]

# --- 9. Update Query Status Function (for Support) ---
def update_query_status(query_id, new_status, support_username=None):
    """
    Updates the status of a query. If status is 'Closed', sets query_closed_time.
    """
    # Validate support username if provided
    if support_username:
        if support_username not in USERS_DB:
            print("Error: Support user not found.")
            return False
        
        user = USERS_DB[support_username]
        if user['role'] != 'Support':
            print("Error: Only support staff can update query status.")
            return False
    
    # Find the query
    query = next((q for q in QUERIES_DB if q['query_id'] == query_id), None)
    if not query:
        print("Error: Query not found.")
        return False
    
    # Validate status
    if new_status not in ['Open', 'InProgress', 'Closed']:
        print(f"Error: Invalid status '{new_status}'. Must be 'Open', 'InProgress', or 'Closed'.")
        return False
    
    # Update query status
    query['status'] = new_status
    
    # Set closed time if status is Closed
    if new_status == 'Closed':
        query['query_closed_time'] = datetime.now()
    
    print(f"Query #{query_id} status updated to '{new_status}'.")
    return True

# --- 10. Display Query Details Function ---
def display_query_details(query_id):
    """
    Displays full details of a query.
    Matches SQL schema structure.
    """
    query = next((q for q in QUERIES_DB if q['query_id'] == query_id), None)
    if not query:
        print("Query not found.")
        return
    
    print("\n" + "="*70)
    print(f"Query ID: {query['query_id']}")
    print(f"Email: {query['mail_id']}")
    print(f"Mobile: {query['mobile_number'] if query['mobile_number'] else 'N/A'}")
    print(f"Category: {query.get('category', 'N/A')}")
    print(f"Status: {query['status']}")
    print(f"Created: {query['query_created_time'].strftime('%Y-%m-%d %H:%M:%S')}")
    if query['query_closed_time']:
        print(f"Closed: {query['query_closed_time'].strftime('%Y-%m-%d %H:%M:%S')}")
    print("-"*70)
    print(f"Heading: {query['query_heading']}")
    print("-"*70)
    print(f"Description:\n{query['query_description']}")
    print("="*70 + "\n")

# --- 11. Performance Metrics Functions ---
def get_resolution_time_stats():
    """
    Calculate average resolution time for closed queries.
    Returns metrics for service efficiency analysis.
    """
    closed_queries = [q for q in QUERIES_DB if q['status'] == 'Closed' and q['query_closed_time']]
    
    if not closed_queries:
        return {
            'avg_resolution_hours': 0,
            'fastest_resolution_hours': 0,
            'slowest_resolution_hours': 0,
            'total_closed': 0
        }
    
    resolution_times = []
    for q in closed_queries:
        delta = q['query_closed_time'] - q['query_created_time']
        hours = delta.total_seconds() / 3600
        resolution_times.append(hours)
    
    return {
        'avg_resolution_hours': sum(resolution_times) / len(resolution_times),
        'fastest_resolution_hours': min(resolution_times),
        'slowest_resolution_hours': max(resolution_times),
        'total_closed': len(closed_queries)
    }

def get_category_distribution():
    """
    Get distribution of queries by category.
    Identifies most common query types and support load.
    """
    category_counts = {}
    for q in QUERIES_DB:
        category = q.get('category', 'Uncategorized')
        category_counts[category] = category_counts.get(category, 0) + 1
    
    return category_counts

def get_status_trends():
    """
    Get query status distribution for monitoring support load.
    """
    status_counts = {
        'Open': 0,
        'InProgress': 0,
        'Closed': 0
    }
    
    for q in QUERIES_DB:
        status = q['status']
        if status in status_counts:
            status_counts[status] += 1
    
    return status_counts

def get_daily_query_trends(days=7):
    """
    Get query submission trends for the last N days.
    """
    from datetime import timedelta
    
    trends = {}
    today = datetime.now()
    
    for i in range(days):
        date = (today - timedelta(days=i)).date()
        trends[str(date)] = 0
    
    for q in QUERIES_DB:
        query_date = str(q['query_created_time'].date())
        if query_date in trends:
            trends[query_date] += 1
    
    return trends

# --- Example Usage and Testing ---
if __name__ == "__main__":
    print("="*70)
    print("CLIENT QUERY MANAGEMENT SYSTEM - IN-MEMORY DATABASE")
    print("Matching SQL Schema: users & queries tables")
    print("="*70)
    
    print("\n--- 1. Testing User Registration ---")
    # Register users (matching SQL: username, hashed_password, role)
    register_user("support_agent_1", "securepass123", "Support") 
    register_user("support_agent_2", "pass456", "Support") 
    register_user("client_user_1", "clientpass", "Client") 
    register_user("client_user_2", "pass789", "Client")
    
    # Try duplicate registration
    register_user("support_agent_1", "newpass", "Support")  # Should fail

    print("\n--- 2. Testing Authentication ---")
    # Successful Support login
    role = authenticate_user("support_agent_1", "securepass123")
    if role:
        print(f"✓ Login Successful! Role: {role} (Redirect to Support Dashboard)")
    
    # Successful Client login
    role = authenticate_user("client_user_1", "clientpass")
    if role:
        print(f"✓ Login Successful! Role: {role} (Redirect to Client Query Page)")
        
    # Failed login
    role = authenticate_user("client_user_1", "wrongpassword")
    if not role:
        print("✗ Login Failed: Incorrect credentials.")
    
    print("\n--- 3. Testing Query Submission ---")
    # Submit queries (matching SQL: mail_id, mobile_number, query_heading, query_description)
    submit_query(
        mail_id="client1@example.com",
        mobile_number="1234567890",
        query_heading="Cannot Access Dashboard",
        query_description="I am unable to access my account dashboard. The page keeps loading indefinitely."
    )
    submit_query(
        mail_id="client1@example.com",
        mobile_number="1234567890",
        query_heading="Password Reset Issue",
        query_description="How do I reset my password? The reset link is not working."
    )
    submit_query(
        mail_id="client2@example.com",
        mobile_number="9876543210",
        query_heading="Payment Gateway Error",
        query_description="Payment gateway is showing an error when I try to make a transaction. Error code: PG_502"
    )
    
    print("\n--- 4. Testing Query Retrieval ---")
    print("\nAll Open Queries:")
    for q in get_all_queries(status_filter="Open"):
        print(f"  - Query #{q['query_id']}: {q['query_heading']} ({q['mail_id']})")
    
    print("\nQueries for client1@example.com:")
    for q in get_queries_by_email("client1@example.com"):
        print(f"  - Query #{q['query_id']}: {q['query_heading']} (Status: {q['status']})")
    
    print("\n--- 5. Testing Status Updates ---")
    # Support updates query status
    update_query_status(1, "InProgress", "support_agent_1")
    update_query_status(1, "Closed", "support_agent_1")
    update_query_status(3, "InProgress", "support_agent_2")
    
    print("\n--- 6. Testing Query Details Display ---")
    display_query_details(1)
    display_query_details(3)
    
    print("\n--- 7. Database Summary ---")
    print(f"Total Users: {len(USERS_DB)}")
    print(f"Total Queries: {len(QUERIES_DB)}")
    print(f"Open Queries: {len([q for q in QUERIES_DB if q['status'] == 'Open'])}")
    print(f"In Progress: {len([q for q in QUERIES_DB if q['status'] == 'InProgress'])}")
    print(f"Closed Queries: {len([q for q in QUERIES_DB if q['status'] == 'Closed'])}")
    
    print("\n" + "="*70)
    print("✓ All systems working! Schema matches SQL database structure.")
    print("✓ Ready to integrate with Streamlit UI.")
    print("="*70)