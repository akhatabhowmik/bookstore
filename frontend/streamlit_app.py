import streamlit as st
import requests
import pandas as pd

# Page configuration
st.set_page_config(page_title="Bookstore Dashboard", page_icon="📚", layout="wide")

# API URL
BASE_URL = "http://127.0.0.1:8000"

st.title("📚 Bookstore Management System")
st.markdown("---")

# Navigation
menu = ["📊 View Books", "➕ Add Book", "📝 Update Book", "🗑️ Delete Book", "📜 Arrival Logs"]
choice = st.sidebar.selectbox("Navigation", menu)

# --- Functions ---
def get_all_books():
    try:
        response = requests.get(f"{BASE_URL}/books")
        if response.status_code == 200:
            return response.json()
        return []
    except Exception as e:
        st.error(f"Error connecting to backend: {e}")
        return []

def get_arrival_logs(isbn=None):
    try:
        url = f"{BASE_URL}/books/{isbn}/entries" if isbn else f"{BASE_URL}/books/entries"
        # Since we only have a specific isbn entries endpoint currently:
        if not isbn:
             # We might need a global logs endpoint or iterate all books.
             # For now, let's just get for a selected book or assume the backend has it.
             st.info("Select a book to view logs.")
             return []
             
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()
        return []
    except Exception as e:
        st.error(f"Error fetching logs: {e}")
        return []

def add_book(data):
    try:
        response = requests.post(f"{BASE_URL}/books", json=data)
        return response
    except Exception as e:
        st.error(f"Error: {e}")

def update_book(isbn, data):
    try:
        response = requests.put(f"{BASE_URL}/books/{isbn}", json=data)
        return response
    except Exception as e:
        st.error(f"Error: {e}")

def delete_book(isbn):
    try:
        response = requests.delete(f"{BASE_URL}/books/{isbn}")
        return response
    except Exception as e:
        st.error(f"Error: {e}")

# --- Views ---
if choice == "📊 View Books":
    st.subheader("Current Inventory")
    books = get_all_books()
    if books:
        df = pd.DataFrame(books)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No books found in the database.")

elif choice == "➕ Add Book":
    st.subheader("Add a New Book")
    with st.form("add_form"):
        isbn = st.text_input("ISBN (Unique ID)")
        title = st.text_input("Title")
        author = st.text_input("Author")
        genre = st.text_input("Genre")
        year = st.number_input("Year", min_value=1000, max_value=2026, value=2024)
        description = st.text_area("Description")
        
        submit = st.form_submit_button("Submit")
        if submit:
            if isbn and title and author:
                new_book = {
                    "isbn": isbn,
                    "title": title, 
                    "author": author, 
                    "genre": genre,
                    "year": year, 
                    "description": description,
                    "quantity": 1
                }
                res = add_book(new_book)
                if res and res.status_code == 200:
                    st.success(f"Successfully added/updated book with ISBN: {isbn}!")
                else:
                    st.error("Failed to add book. Make sure the backend is running.")
            else:
                st.warning("Please fill in ISBN, Title, and Author.")

elif choice == "📝 Update Book":
    st.subheader("Update Book Details")
    books = get_all_books()
    if books:
        # Create a list for selection
        book_list = {f"{b['isbn']} - {b['title']}": b for b in books}
        book_selection = st.selectbox("Select a book to update", list(book_list.keys()))
        selected_book = book_list[book_selection]
        
        with st.form("update_form"):
            u_isbn = st.text_input("ISBN", value=selected_book['isbn'], disabled=True)
            u_title = st.text_input("Title", value=selected_book['title'])
            u_author = st.text_input("Author", value=selected_book['author'])
            u_genre = st.text_input("Genre", value=selected_book['genre'] or "")
            u_year = st.number_input("Year", min_value=1000, max_value=2026, value=selected_book['year'])
            u_description = st.text_area("Description", value=selected_book['description'] or "")
            u_quantity = st.number_input("Quantity", min_value=0, value=selected_book['quantity'])
            
            update_submit = st.form_submit_button("Update")
            if update_submit:
                updated_data = {
                    "isbn": u_isbn,
                    "title": u_title, 
                    "author": u_author, 
                    "genre": u_genre,
                    "year": u_year, 
                    "description": u_description,
                    "quantity": u_quantity
                }
                res = update_book(u_isbn, updated_data)
                if res and res.status_code == 200:
                    st.success("Book updated successfully!")
                else:
                    st.error("Failed to update book.")
    else:
        st.info("No books to update.")

elif choice == "🗑️ Delete Book":
    st.subheader("Remove a Book")
    books = get_all_books()
    if books:
        book_list = {f"{b['isbn']} - {b['title']}": b for b in books}
        book_selection = st.selectbox("Select a book to delete", list(book_list.keys()))
        selected_book = book_list[book_selection]
        
        if st.button(f"Delete '{selected_book['title']}'", type="primary"):
            res = delete_book(selected_book['isbn'])
            if res and res.status_code == 200:
                st.success("Book deleted successfully!")
                st.rerun()
            else:
                st.error("Failed to delete book.")
    else:
        st.info("No books to delete.")

elif choice == "📜 Arrival Logs":
    st.subheader("Book Arrival History")
    books = get_all_books()
    if books:
        book_list = {f"{b['isbn']} - {b['title']}": b['isbn'] for b in books}
        selected_isbn = st.selectbox("Select a book to view its entry history", ["(All Logs)"] + list(book_list.keys()))
        
        if selected_isbn == "(All Logs)":
            st.info("Please select a specific book to view its arrival logs.")
        else:
            isbn = book_list[selected_isbn]
            logs = get_arrival_logs(isbn)
            if logs:
                log_df = pd.DataFrame(logs)
                # Reorder columns for better reading
                cols = ['timestamp', 'title', 'isbn', 'id']
                log_df = log_df[[c for c in cols if c in log_df.columns]]
                st.table(log_df)
            else:
                st.info("No entries found for this book.")
    else:
        st.info("No books found.")
