import json

DATA_FILE = "movies.json"

# ---------- DATA STRUCTURE ----------

movies = {
    "The Dark Knight": {
        "year": 2008,
        "genre": "Action",
        "director": "Christopher Nolan",
        "actors": ["Christian Bale", "Heath Ledger", "Aaron Eckhart"]
    },
    "Inception": {
        "year": 2010,
        "genre": "Sci-Fi",
        "director": "Christopher Nolan",
        "actors": ["Leonardo DiCaprio", "Joseph Gordon-Levitt", "Elliot Page"]
    }
}

# ---------- SAVE / LOAD ----------

def load_data():
    global movies
    try:
        with open(DATA_FILE, "r") as f:
            movies = json.load(f)
        print("Data loaded from file.")
    except FileNotFoundError:
        print("No existing data file found. Starting with default movies.")
    except json.JSONDecodeError:
        print("Data file is corrupted. Starting with default movies.")

def save_data():
    with open(DATA_FILE, "w") as f:
        json.dump(movies, f, indent=4)
    print("Data saved to file.")

# ---------- HELPER INPUTS ----------

def input_non_empty(prompt):
    value = input(prompt).strip()
    if not value:
        print("Input cannot be empty.")
        return None
    return value

def input_int(prompt):
    value = input(prompt).strip()
    if not value.isdigit():
        print("Year must be a number.")
        return None
    return int(value)

def input_actors():
    actors_str = input("Enter actors (comma-separated): ").strip()
    if not actors_str:
        print("Actors list cannot be empty.")
        return None
    return [a.strip() for a in actors_str.split(",") if a.strip()]

# ---------- CORE OPERATIONS ----------

def add_movie():
    print("\n--- Add New Movie ---")
    title = input_non_empty("Title: ")
    if title is None:
        return
    if title in movies:
        print("Movie already exists.")
        return

    year = input_int("Year (e.g., 2010): ")
    if year is None:
        return

    genre = input_non_empty("Genre: ")
    if genre is None:
        return

    director = input_non_empty("Director: ")
    if director is None:
        return

    actors = input_actors()
    if actors is None:
        return

    movies[title] = {
        "year": year,
        "genre": genre,
        "director": director,
        "actors": actors
    }
    print(f"Movie '{title}' added.")

def edit_movie():
    print("\n--- Edit Movie ---")
    title = input_non_empty("Enter the title of the movie to edit: ")
    if title is None:
        return
    if title not in movies:
        print("Movie not found.")
        return

    movie = movies[title]
    print(f"Current data: {movie}")

    new_title = input("New title (leave blank to keep current): ").strip()
    if new_title:
        movies[new_title] = movies.pop(title)
        title = new_title
        movie = movies[title]

    year_str = input("New year (leave blank to keep current): ").strip()
    if year_str:
        if not year_str.isdigit():
            print("Invalid year. Skipping year update.")
        else:
            movie["year"] = int(year_str)

    genre = input("New genre (leave blank to keep current): ").strip()
    if genre:
        movie["genre"] = genre

    director = input("New director (leave blank to keep current): ").strip()
    if director:
        movie["director"] = director

    actors_str = input("New actors (comma-separated, leave blank to keep current): ").strip()
    if actors_str:
        movie["actors"] = [a.strip() for a in actors_str.split(",") if a.strip()]

    print(f"Movie '{title}' updated.")

def delete_movie():
    print("\n--- Delete Movie ---")
    title = input_non_empty("Enter the title of the movie to delete: ")
    if title is None:
        return
    if title in movies:
        del movies[title]
        print(f"Movie '{title}' deleted.")
    else:
        print("Movie not found.")

def view_all_movies():
    print("\n--- All Movies ---")
    if not movies:
        print("No movies in database.")
        return
    for title, info in movies.items():
        print(f"\nTitle: {title}")
        for key, value in info.items():
            print(f"  {key}: {value}")

def search_movies():
    print("\n--- Search Movies ---")
    print("Search by:")
    print("1. Title")
    print("2. Director")
    print("3. Genre")
    print("4. Actor")
    choice = input("Enter choice: ").strip()

    query = input("Enter search text: ").strip().lower()
    if not query:
        print("Search text cannot be empty.")
        return

    results = []

    for title, info in movies.items():
        if choice == "1":
            if query in title.lower():
                results.append((title, info))
        elif choice == "2":
            if query in info["director"].lower():
                results.append((title, info))
        elif choice == "3":
            if query in info["genre"].lower():
                results.append((title, info))
        elif choice == "4":
            if any(query in actor.lower() for actor in info["actors"]):
                results.append((title, info))
        else:
            print("Invalid choice.")
            return

    if not results:
        print("No movies found.")
    else:
        print(f"\nFound {len(results)} movie(s):")
        for title, info in results:
            print(f"\nTitle: {title}")
            for key, value in info.items():
                print(f"  {key}: {value}")

# ---------- MENU LOOP ----------

def main():
    load_data()
    while True:
        print("\nMovie Database")
        print("1. Add movie")
        print("2. Edit movie")
        print("3. Delete movie")
        print("4. View all movies")
        print("5. Search movies")
        print("6. Save data")
        print("7. Quit")
        choice = input("Enter choice: ").strip()

        if choice == "1":
            add_movie()
        elif choice == "2":
            edit_movie()
        elif choice == "3":
            delete_movie()
        elif choice == "4":
            view_all_movies()
        elif choice == "5":
            search_movies()
        elif choice == "6":
            save_data()
        elif choice == "7":
            save_data()
            print("Goodbye.")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()