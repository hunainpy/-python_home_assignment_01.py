# Movie Watchlist

movies = ["Avatar", "Inception", "Titanic"]

new_movie = input("Add a movie: ")
movies.append(new_movie)

remove_movie = input("Remove a movie: ")
movies.remove(remove_movie)

replace_movie = input("Replace first movie with: ")
movies[0] = replace_movie

print("---- Watchlist ----")
print("Movies:", movies)