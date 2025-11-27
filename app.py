import streamlit as st
import pandas as pd
from datetime import datetime
from harsha import (
    register_user, authenticate_user, submit_query, 
    get_all_queries, get_queries_by_email, update_query_status,
    get_resolution_time_stats, get_category_distribution, 
    get_status_trends, get_daily_query_trends,
    USERS_DB, QUERIES_DB
)

# Page configuration
st.set_page_config(
    page_title="Client Query Management System",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'username' not in st.session_state:
    st.session_state.username = None
if 'role' not in st.session_state:
    st.session_state.role = None

# CSS Styling
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem;
        background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
    }
    .status-open {
        background-color: #ff6b6b;
        color: white;
        padding: 5px 10px;
        border-radius: 5px;
        font-weight: bold;
    }
    .status-inprogress {
        background-color: #ffd93d;
        color: black;
        padding: 5px 10px;
        border-radius: 5px;
        font-weight: bold;
    }
    .status-closed {
        background-color: #6bcf7f;
        color: white;
        padding: 5px 10px;
        border-radius: 5px;
        font-weight: bold;
    }
    .query-card {
        background-color: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 5px solid #667eea;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

def logout():
    """Logout function"""
    st.session_state.logged_in = False
    st.session_state.username = None
    st.session_state.role = None
    st.rerun()

def login_page():
    """Login page for users"""
    st.markdown('<div class="main-header">📋 Client Query Management System</div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("### 🔐 Login")
        
        tab1, tab2 = st.tabs(["Login", "Register"])
        
        with tab1:
            with st.form("login_form"):
                username = st.text_input("Username", placeholder="Enter your username")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                submit = st.form_submit_button("Login", use_container_width=True)
                
                if submit:
                    if username and password:
                        role = authenticate_user(username, password)
                        if role:
                            st.session_state.logged_in = True
                            st.session_state.username = username
                            st.session_state.role = role
                            st.success(f"✓ Welcome {username}! Redirecting to {role} Dashboard...")
                            st.rerun()
                        else:
                            st.error("❌ Invalid username or password!")
                    else:
                        st.warning("⚠️ Please enter both username and password.")
        
        with tab2:
            with st.form("register_form"):
                new_username = st.text_input("Username", placeholder="Choose a username", key="reg_user")
                new_password = st.text_input("Password", type="password", placeholder="Choose a password", key="reg_pass")
                confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm password", key="reg_confirm")
                role = st.selectbox("Role", ["Client", "Support"])
                register = st.form_submit_button("Register", use_container_width=True)
                
                if register:
                    if new_username and new_password and confirm_password:
                        if new_password != confirm_password:
                            st.error("❌ Passwords do not match!")
                        elif len(new_password) < 6:
                            st.error("❌ Password must be at least 6 characters!")
                        else:
                            if register_user(new_username, new_password, role):
                                st.success(f"✓ Account created successfully! Please login.")
                            else:
                                st.error("❌ Username already exists!")
                    else:
                        st.warning("⚠️ Please fill in all fields.")

def client_dashboard():
    """Client dashboard - submit and view queries"""
    
    # Header with logout
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(f'<div class="main-header">👤 Client Dashboard - Welcome {st.session_state.username}!</div>', unsafe_allow_html=True)
    with col2:
        st.write("")
        st.write("")
        if st.button("🚪 Logout", use_container_width=True):
            logout()
    
    # Tabs for different sections
    tab1, tab2 = st.tabs(["📝 Submit New Query", "📋 My Queries"])
    
    with tab1:
        st.markdown("### Submit a New Query")
        
        with st.form("submit_query_form"):
            col1, col2 = st.columns(2)
            with col1:
                mail_id = st.text_input("Email Address *", placeholder="your.email@example.com")
            with col2:
                mobile_number = st.text_input("Mobile Number", placeholder="1234567890 (Optional)")
            
            query_heading = st.text_input("Query Heading *", placeholder="Brief title of your query")
            query_description = st.text_area("Query Description *", placeholder="Describe your issue in detail...", height=150)
            
            submit = st.form_submit_button("Submit Query", use_container_width=True)
            
            if submit:
                if mail_id and query_heading and query_description:
                    query_id = submit_query(mail_id, mobile_number, query_heading, query_description)
                    if query_id:
                        st.success(f"✅ Query submitted successfully! Query ID: #{query_id}")
                        st.balloons()
                else:
                    st.error("❌ Please fill in all required fields (Email, Heading, and Description)")
    
    with tab2:
        st.markdown("### Your Submitted Queries")
        
        # Filter options
        col1, col2 = st.columns([2, 1])
        with col1:
            email_filter = st.text_input("🔍 Filter by Email", placeholder="Enter email to filter")
        with col2:
            status_filter = st.selectbox("Filter by Status", ["All", "Open", "InProgress", "Closed"])
        
        # Get queries
        if email_filter:
            queries = get_queries_by_email(email_filter)
        else:
            queries = QUERIES_DB
        
        # Apply status filter
        if status_filter != "All":
            queries = [q for q in queries if q['status'] == status_filter]
        
        if queries:
            st.info(f"📊 Total Queries: {len(queries)}")
            
            # Display queries
            for query in sorted(queries, key=lambda x: x['query_created_time'], reverse=True):
                status_class = f"status-{query['status'].lower()}"
                
                with st.container():
                    st.markdown(f"""
                    <div class="query-card">
                        <h4>🎫 Query #{query['query_id']}: {query['query_heading']}</h4>
                        <p><strong>Status:</strong> <span class="{status_class}">{query['status']}</span></p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.write(f"📧 **Email:** {query['mail_id']}")
                    with col2:
                        st.write(f"📱 **Mobile:** {query['mobile_number'] or 'N/A'}")
                    with col3:
                        st.write(f"🏷️ **Category:** {query.get('category', 'N/A')}")
                    with col4:
                        st.write(f"🕒 **Created:** {query['query_created_time'].strftime('%Y-%m-%d %H:%M')}")
                    
                    with st.expander("📄 View Full Description"):
                        st.write(query['query_description'])
                        if query['query_closed_time']:
                            st.success(f"✅ Closed on: {query['query_closed_time'].strftime('%Y-%m-%d %H:%M:%S')}")
                    
                    st.markdown("---")
        else:
            st.info("📭 No queries found. Submit your first query above!")

def support_dashboard():
    """Support dashboard - view and manage all queries"""
    
    # Header with logout
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(f'<div class="main-header">🛠️ Support Dashboard - Welcome {st.session_state.username}!</div>', unsafe_allow_html=True)
    with col2:
        st.write("")
        st.write("")
        if st.button("🚪 Logout", use_container_width=True):
            logout()
    
    # Statistics
    total_queries = len(QUERIES_DB)
    open_queries = len([q for q in QUERIES_DB if q['status'] == 'Open'])
    inprogress_queries = len([q for q in QUERIES_DB if q['status'] == 'InProgress'])
    closed_queries = len([q for q in QUERIES_DB if q['status'] == 'Closed'])
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📊 Total Queries", total_queries)
    with col2:
        st.metric("🔴 Open", open_queries)
    with col3:
        st.metric("🟡 In Progress", inprogress_queries)
    with col4:
        st.metric("🟢 Closed", closed_queries)
    
    st.markdown("---")
    
    # Performance Metrics Section
    st.markdown("### 📊 Performance Insights & Analytics")
    
    # Resolution Time Stats
    resolution_stats = get_resolution_time_stats()
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("⏱️ Avg Resolution Time", 
                  f"{resolution_stats['avg_resolution_hours']:.1f} hrs" if resolution_stats['avg_resolution_hours'] > 0 else "N/A")
    with col2:
        st.metric("⚡ Fastest Resolution", 
                  f"{resolution_stats['fastest_resolution_hours']:.1f} hrs" if resolution_stats['fastest_resolution_hours'] > 0 else "N/A")
    with col3:
        st.metric("🐌 Slowest Resolution", 
                  f"{resolution_stats['slowest_resolution_hours']:.1f} hrs" if resolution_stats['slowest_resolution_hours'] > 0 else "N/A")
    
    # Category Distribution
    st.markdown("#### 🏷️ Query Categories Distribution")
    category_dist = get_category_distribution()
    if category_dist:
        cat_df = pd.DataFrame(list(category_dist.items()), columns=['Category', 'Count'])
        cat_df = cat_df.sort_values('Count', ascending=False)
        
        col1, col2 = st.columns([2, 1])
        with col1:
            st.bar_chart(cat_df.set_index('Category'))
        with col2:
            st.dataframe(cat_df, use_container_width=True, hide_index=True)
    
    # Daily Trends
    st.markdown("#### 📈 Query Submission Trends (Last 7 Days)")
    daily_trends = get_daily_query_trends(7)
    if daily_trends:
        trends_df = pd.DataFrame(list(daily_trends.items()), columns=['Date', 'Queries'])
        trends_df = trends_df.sort_values('Date')
        st.line_chart(trends_df.set_index('Date'))
    
    st.markdown("---")
    
    # Filter options
    col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
    with col1:
        search_email = st.text_input("🔍 Search by Email", placeholder="Enter email to search")
    with col2:
        status_filter = st.selectbox("Filter by Status", ["All", "Open", "InProgress", "Closed"])
    with col3:
        # Get unique categories
        all_categories = list(set([q.get('category', 'N/A') for q in QUERIES_DB]))
        category_filter = st.selectbox("Filter by Category", ["All"] + sorted(all_categories))
    with col4:
        sort_by = st.selectbox("Sort by", ["Newest First", "Oldest First", "Query ID"])
    
    # Get and filter queries
    if search_email:
        queries = get_queries_by_email(search_email)
    else:
        if status_filter == "All":
            queries = get_all_queries()
        else:
            queries = get_all_queries(status_filter=status_filter)
    
    # Apply category filter
    if category_filter != "All":
        queries = [q for q in queries if q.get('category', 'N/A') == category_filter]
    
    # Sort queries
    if sort_by == "Newest First":
        queries = sorted(queries, key=lambda x: x['query_created_time'], reverse=True)
    elif sort_by == "Oldest First":
        queries = sorted(queries, key=lambda x: x['query_created_time'])
    else:
        queries = sorted(queries, key=lambda x: x['query_id'])
    
    st.markdown(f"### 📋 All Queries ({len(queries)} found)")
    
    if queries:
        # Display queries with management options
        for query in queries:
            status_class = f"status-{query['status'].lower()}"
            
            with st.container():
                st.markdown(f"""
                <div class="query-card">
                    <h4>🎫 Query #{query['query_id']}: {query['query_heading']}</h4>
                    <p><strong>Status:</strong> <span class="{status_class}">{query['status']}</span></p>
                </div>
                """, unsafe_allow_html=True)
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.write(f"📧 **Email:** {query['mail_id']}")
                with col2:
                    st.write(f"📱 **Mobile:** {query['mobile_number'] or 'N/A'}")
                with col3:
                    st.write(f"🏷️ **Category:** {query.get('category', 'N/A')}")
                with col4:
                    st.write(f"🕒 **Created:** {query['query_created_time'].strftime('%Y-%m-%d %H:%M')}")
                
                with st.expander("📄 View Details & Update Status"):
                    st.markdown(f"**Description:**")
                    st.write(query['query_description'])
                    
                    if query['query_closed_time']:
                        st.success(f"✅ Closed on: {query['query_closed_time'].strftime('%Y-%m-%d %H:%M:%S')}")
                    
                    st.markdown("---")
                    st.markdown("**Update Status:**")
                    
                    col1, col2 = st.columns([2, 1])
                    with col1:
                        new_status = st.selectbox(
                            "Change Status",
                            ["Open", "InProgress", "Closed"],
                            index=["Open", "InProgress", "Closed"].index(query['status']),
                            key=f"status_{query['query_id']}"
                        )
                    with col2:
                        if st.button("Update", key=f"update_{query['query_id']}"):
                            if update_query_status(query['query_id'], new_status, st.session_state.username):
                                st.success(f"✅ Status updated to {new_status}!")
                                st.rerun()
                
                st.markdown("---")
    else:
        st.info("📭 No queries found matching your filters.")
    
    # Export to CSV
    if queries:
        st.markdown("---")
        st.markdown("### 📥 Export Data")
        
        df = pd.DataFrame([
            {
                'Query ID': q['query_id'],
                'Email': q['mail_id'],
                'Mobile': q['mobile_number'],
                'Category': q.get('category', 'N/A'),
                'Heading': q['query_heading'],
                'Description': q['query_description'],
                'Status': q['status'],
                'Created': q['query_created_time'].strftime('%Y-%m-%d %H:%M:%S'),
                'Closed': q['query_closed_time'].strftime('%Y-%m-%d %H:%M:%S') if q['query_closed_time'] else 'N/A'
            }
            for q in queries
        ])
        
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Download as CSV",
            data=csv,
            file_name=f"queries_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )

def main():
    """Main application logic"""
    
    if not st.session_state.logged_in:
        login_page()
    else:
        if st.session_state.role == "Client":
            client_dashboard()
        elif st.session_state.role == "Support":
            support_dashboard()

if __name__ == "__main__":
    main()
