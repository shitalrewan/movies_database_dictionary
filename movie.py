import json
import os
import subprocess 

# Define dictionary of movies and their information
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
        "actors": ["Leonardo DiCaprio", "Joseph Gordon-Levitt", "Ellen Page"]
    },
    "Pulp Fiction": {
        "year": 1994,
        "genre": "Crime",
        "director": "Quentin Tarantino",
        "actors": ["John Travolta", "Samuel L. Jackson", "Uma Thurman"]
    }
}

# Print out the movies and their information using square bracket syntax and .keys and .values
for movie in movies:
    print(f"Movie: {movie}")
    for key, value in movies[movie].items():
        print(f"{key}: {value}")
    print()

# Update an element in the dictionary
movies["The Dark Knight"]["year"] = 2009

# Delete an element from the dictionary
del movies["Pulp Fiction"]

# Get a value from the dictionary using .get
genre = movies.get("Inception").get("genre")
print(f"The genre of Inception is {genre}.")

def add_movie():
    title = input("Enter the movie title: ")
    year = int(input("Enter the release year: "))
    genre = input("Enter the movie genre: ")
    director = input("Enter the name of the director: ")
    actors = input("Enter the names of the actors (separated by commas): ") 
    actors_list = [actor.strip() for actor in actors.split(",")]

    movies[title] ={
        "year" : year,
        "genre" : genre,
        "director" : director,
        "actors" : actors_list
    }

    print(f'{title} has been added to the movies database.')


def edit_movie():
    title = input("Enter the movie title you want to update: ")
    if title in movies:
        print(f"This is the current information about {title}:")
        print(json.dumps(movies[title], indent=4))

        # prompt user for update
        genre = input("Enter the movie genre (or press Enter to keep current value): ")
        year = input("Enter the movie year (or press Enter to keep current value): ")
        director = input("Enter the movie director (or press Enter to keep current value): ")
        actors = input("Enter the movie actors (or press Enter to keep current value): ")
        actors_list = [actor.strip() for actor in actors.split(",")]
        if genre:
            movies[title]["genre"] = genre
        if year:
            movies[title]["year"] = year
        if director:
            movies[title]["director"] = director
        if actors:
            movies[title]["actors"] = actors_list
        
        print("{title} has been updated")
        print(movies[title])
    else:
        print("{title} is not in the database")

def delete_movie():
    title = input("Enter the Movie title you want to delete: ")
    print(movies)
    if title in movies:
        del movies[title]
        print(f"{title} has been deleted")
    else:
        print(f"{title} is not present in the database/ Movie not found")

def view_all_movies():
    print("All the movies in the Database: ")
    for movie, info in movies.items():
        print(f"{movie}: {json.dumps(info, indent=4)}")

def search_movies():
    print("Search movie in the database")
    criteria = input("Enter the search Criteria: ")
    matches=[]
    for title, info in movies.items():
        if criteria in title or criteria in info["genre"] or criteria in info["director"] or criteria in info["actors"]:
            matches.append(title)
    if matches:
        print("Movies matching your criteria: ")
        for match in matches:
            print(f"{match}: {json.dumps(movies[match], indent=4)}")
    else:
        print("No movies found with given criteria")

def save_data():
    file_name = input("Enter the filename to save movies database: ")
    with open(file_name, "w") as file:
        json.dump(movies, file, indent=4)
    print("Data saved Successfully.")

def load_data():
    file_name = input("Enter filename you want to read: ")
    with open(file_name,"r") as file:
       data = json.load(file)
    global movies
    movies= data
    print("data load successfully")
    print(movies)
    subprocess.Popen(['notepad.exe', file_name])

while True:
    print("Select options from below: ")

    print("option 1: Add movie")    
    print("option 2: Edit movie")
    print("option 3: delete movie")
    print("option 4: View movie")
    print("option 5. Search movies")
    print("option 6. Save data to file")
    print("option 7. Load data from file")
    print("option 8. Exit\n")

    choice = input("Enter your choice: ")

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
        load_data()
    elif choice == "8":
        exit()
    else:
        print("Invalid choice. Please try again.")
