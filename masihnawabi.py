import math

# 1. DATA STORAGE and HASHING (Movie Registry)
# Dictionary for O(1) access time (Hash Table concept)
movie_registry = {
    1: {"id": 1, "title": "The Matrix", "genres": ["Sci-Fi", "Action"], "sum_rating": 480, "count": 100},
    2: {"id": 2, "title": "Inception", "genres": ["Sci-Fi", "Action", "Thriller"], "sum_rating": 450, "count": 95},
    3: {"id": 3, "title": "Interstellar", "genres": ["Sci-Fi", "Drama"], "sum_rating": 470, "count": 100},
    4: {"id": 4, "title": "The Godfather", "genres": ["Crime", "Drama"], "sum_rating": 490, "count": 100},
    5: {"id": 5, "title": "Pulp Fiction", "genres": ["Crime", "Thriller"], "sum_rating": 430, "count": 90},
    6: {"id": 6, "title": "The Dark Knight", "genres": ["Action", "Crime", "Drama"], "sum_rating": 485, "count": 100},
    7: {"id": 7, "title": "Schindler's List", "genres": ["Drama", "History"], "sum_rating": 460, "count": 95},
    8: {"id": 8, "title": "Forrest Gump", "genres": ["Drama", "Romance"], "sum_rating": 440, "count": 100},
    9: {"id": 9, "title": "The Shawshank Redemption", "genres": ["Drama"], "sum_rating": 495, "count": 100},
    10: {"id": 10, "title": "Gladiator", "genres": ["Action", "Adventure", "Drama"], "sum_rating": 420, "count": 90},
    11: {"id": 11, "title": "Alien", "genres": ["Sci-Fi", "Horror"], "sum_rating": 380, "count": 85},
    12: {"id": 12, "title": "The Silence of the Lambs", "genres": ["Crime", "Horror", "Thriller"], "sum_rating": 410, "count": 90},
    13: {"id": 13, "title": "Seven", "genres": ["Crime", "Mystery", "Thriller"], "sum_rating": 390, "count": 85},
    14: {"id": 14, "title": "The Prestige", "genres": ["Drama", "Mystery", "Sci-Fi"], "sum_rating": 445, "count": 95},
    15: {"id": 15, "title": "Memento", "genres": ["Mystery", "Thriller"], "sum_rating": 405, "count": 90},
    16: {"id": 16, "title": "The Lion King", "genres": ["Animation", "Adventure", "Drama"], "sum_rating": 475, "count": 100},
    17: {"id": 17, "title": "Spirited Away", "genres": ["Animation", "Adventure", "Fantasy"], "sum_rating": 480, "count": 100},
    18: {"id": 18, "title": "Back to the Future", "genres": ["Sci-Fi", "Adventure", "Comedy"], "sum_rating": 455, "count": 100},
    19: {"id": 19, "title": "Blade Runner 2049", "genres": ["Sci-Fi", "Drama"], "sum_rating": 340, "count": 80},
    20: {"id": 20, "title": "Parasite", "genres": ["Drama", "Thriller", "Comedy"], "sum_rating": 465, "count": 100}
}

# Compute average rating for each movie
for mid in movie_registry:
    m = movie_registry[mid]
    m["avg"] = round(m["sum_rating"] / m["count"], 2)

# User rating storage (Hash Table concept)
user_personal_ratings = {}

# 2. QUEUE (FIFO)
# Stores last 5 watched movies
viewing_history = []

def add_to_history(movie_id):
    if movie_id in viewing_history:
        viewing_history.remove(movie_id)
    viewing_history.append(movie_id)
    if len(viewing_history) > 5:
        viewing_history.pop(0)

# --- 3. GRAPH (Adjacency List) ---
# Movies connected by shared genres
movie_graph = {}

def build_movie_graph():
    for id1, m1 in movie_registry.items():
        movie_graph[id1] = []
        for id2, m2 in movie_registry.items():
            if id1 != id2:
                if set(m1["genres"]) & set(m2["genres"]):
                    movie_graph[id1].append(id2)

build_movie_graph()

#4. CORE FUNCTIONS ---

def get_all_movies():
    print(f"{'ID':<4} | {'Title':<30} | {'Genres':<35} | {'Rating':<6}")
    print("-" * 80)
    for mid, m in movie_registry.items():
        print(f"{mid:<4} | {m['title']:<30} | {', '.join(m['genres']):<35} | {m['avg']:<6}")

def get_top_5():
    sorted_movies = sorted(movie_registry.values(), key=lambda x: x['avg'], reverse=True)
    print("\n--- TOP 5 MOVIES ---")
    for i in range(5):
        m = sorted_movies[i]
        print(f"{i+1}. {m['title']} (Rating: {m['avg']})")

def rate_movie(movie_id, score):
    if movie_id not in movie_registry:
        print("Error: Movie ID not found.")
        return

    m = movie_registry[movie_id]

    # Update rating logic (average recalculation)
    if movie_id in user_personal_ratings:
        m["sum_rating"] = m["sum_rating"] - user_personal_ratings[movie_id] + score
    else:
        m["sum_rating"] += score
        m["count"] += 1

    user_personal_ratings[movie_id] = score
    m["avg"] = round(m["sum_rating"] / m["count"], 2)
    print(f"Success: Rating saved for '{m['title']}' | New Avg: {m['avg']}")

def get_recommendations():
    if not viewing_history:
        print("Watch some movies first for recommendations.")
        return

    start_node = viewing_history[-1]

    # BFS (Graph traversal)
    queue = [start_node]
    visited = {start_node}
    recommendations = []

    while queue:
        current = queue.pop(0)

        for neighbor in movie_graph[current]:
            if neighbor not in visited and neighbor not in viewing_history:
                visited.add(neighbor)
                recommendations.append(neighbor)
                queue.append(neighbor)

            if len(recommendations) >= 10:
                break
        if len(recommendations) >= 10:
            break

    recommended_movies = [movie_registry[rid] for rid in recommendations]
    recommended_movies.sort(key=lambda x: x['avg'], reverse=True)

    print(f"\n--- RECOMMENDED BASED ON {movie_registry[start_node]['title']} ---")

    if not recommended_movies:
        print("No recommendations found.")
    else:
        for m in recommended_movies[:5]:
            print(f"- {m['title']} | {', '.join(m['genres'])} | {m['avg']}")

# --- 5. MAIN MENU ---

def main():
    while True:
        print("\n==============================")
        print(" MOVIE RECOMMENDATION SYSTEM ")
        print("==============================")
        print("1. View Movies")
        print("2. Top 5 Movies")
        print("3. Watch Movie")
        print("4. Rate Movie")
        print("5. Watch History")
        print("6. Recommendations")
        print("0. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            get_all_movies()

        elif choice == '2':
            get_top_5()

        elif choice == '3':
            try:
                mid = int(input("Movie ID: "))
                if mid in movie_registry:
                    add_to_history(mid)
                    print("Watching:", movie_registry[mid]['title'])
            except:
                print("Invalid input.")

        elif choice == '4':
            try:
                mid = int(input("Movie ID: "))
                score = float(input("Rating (1-5): "))
                if 1 <= score <= 5:
                    rate_movie(mid, score)
            except:
                print("Invalid input.")

        elif choice == '5':
            print("\n--- HISTORY ---")
            for r in reversed(viewing_history):
                print(movie_registry[r]['title'])

        elif choice == '6':
            get_recommendations()

        elif choice == '0':
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()