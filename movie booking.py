# movie_booking.py

users = {}  # Stores user accounts as {email: {"name": ..., "password": ...}}
current_user = None  # Tracks who is logged in

movies = {
    1: {"name": "Avengers: Endgame", "available_seats": 50, "price": 250},
    2: {"name": "Spider-Man: No Way Home", "available_seats": 40, "price": 200},
    3: {"name": "Joker", "available_seats": 30, "price": 180},
    4: {"name": "Pushpa 2", "available_seats": 60, "price": 220}
}

bookings = {}  # Each user’s bookings stored as {email: [list of bookings]}

# ---------------- Registration and Login ----------------

def register():
    print("\n📝 Register New Account")
    name = input("Enter your name: ")
    email = input("Enter your email: ")
    password = input("Create a password: ")

    if email in users:
        print("⚠️ Email already registered! Please log in.")
        return

    users[email] = {"name": name, "password": password}
    print(f"✅ Registration successful! Welcome, {name}.")

def login():
    global current_user
    print("\n🔐 Login")
    email = input("Enter your email: ")
    password = input("Enter your password: ")

    if email in users and users[email]["password"] == password:
        current_user = email
        print(f"✅ Welcome back, {users[email]['name']}!")
    else:
        print("❌ Invalid email or password.")

def logout():
    global current_user
    if current_user:
        print(f"👋 Logged out {users[current_user]['name']}")
        current_user = None
    else:
        print("⚠️ No user logged in.")

# ---------------- Movie Booking System ----------------

def show_movies():
    print("\n🎬 Available Movies:")
    for movie_id, movie in movies.items():
        print(f"{movie_id}. {movie['name']} (Seats: {movie['available_seats']}, Price: ₹{movie['price']})")

def book_ticket():
    if not current_user:
        print("🔒 Please log in before booking a movie!")
        return

    show_movies()
    try:
        movie_id = int(input("\nEnter movie number you want to book: "))
        if movie_id not in movies:
            print("❌ Invalid movie number.")
            return

        movie = movies[movie_id]
        print(f"You selected: {movie['name']}")

        tickets = int(input("Enter number of tickets: "))
        if tickets <= 0:
            print("❌ Invalid ticket count.")
            return

        if tickets > movie['available_seats']:
            print("❌ Not enough seats available.")
            return

        total = tickets * movie['price']
        print(f"💰 Total amount to pay: ₹{total}")
        confirm = input("Confirm booking? (yes/no): ").lower()

        if confirm == "yes":
            movie['available_seats'] -= tickets

            if current_user not in bookings:
                bookings[current_user] = []

            bookings[current_user].append({
                "movie": movie['name'],
                "tickets": tickets,
                "total": total
            })
            print(f"✅ Booking successful for {tickets} tickets of '{movie['name']}'!")
        else:
            print("❌ Booking cancelled.")

    except ValueError:
        print("⚠️ Please enter valid input.")

def view_bookings():
    if not current_user:
        print("🔒 Please log in to view your bookings!")
        return

    user_bookings = bookings.get(current_user, [])
    if not user_bookings:
        print("\n📭 No bookings yet.")
    else:
        print(f"\n🎟️ {users[current_user]['name']}'s Bookings:")
        for b in user_bookings:
            print(f"- {b['movie']} | Tickets: {b['tickets']} | Paid: ₹{b['total']}")

# ---------------- Main Menu ----------------

def main():
    while True:
        print("\n====== 🎥 Movie Booking System ======")
        print("1. Register")
        print("2. Login")
        print("3. Show Movies")
        print("4. Book Tickets")
        print("5. View My Bookings")
        print("6. Logout")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register()
        elif choice == "2":
            login()
        elif choice == "3":
            show_movies()
        elif choice == "4":
            book_ticket()
        elif choice == "5":
            view_bookings()
        elif choice == "6":
            logout()
        elif choice == "7":
            print("👋 Thank you for using Movie Booking App!")
            break
        else:
            print("⚠️ Invalid choice, try again.")

if __name__ == "__main__":
    main()
