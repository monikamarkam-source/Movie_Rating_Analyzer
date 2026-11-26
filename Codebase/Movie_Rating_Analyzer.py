import pandas as pd
import matplotlib.pyplot as plt


def load_and_clean_data(filename):
    try:
        df = pd.read_csv(filename)

        required_columns = ["Movie", "Genre", "Rating"]

        for column in required_columns:
            if column not in df.columns:
                print(f"Missing column: {column}")
                return pd.DataFrame()

        valid_rows = []

        for index, row in df.iterrows():
            row_number = index + 2

            movie = str(row["Movie"]).strip()
            genre = str(row["Genre"]).strip()
            rating = pd.to_numeric(row["Rating"], errors="coerce")

            if (not movie or movie.lower() == "nan"
                    or not genre or genre.lower() == "nan"):
                print(f"Row {row_number} skipped: Missing data")
                continue

            if pd.isna(rating):
                print(f"Row {row_number} skipped: Invalid Rating '{row['Rating']}'")
                continue

            if rating < 0 or rating > 10:
                print(
                    f"Row {row_number} skipped: "
                    f"Rating {rating:g} must be between 0 and 10."
                )
                continue

            valid_rows.append({
                "Movie": movie,
                "Genre": genre,
                "Rating": float(rating)
            })

        clean_df = pd.DataFrame(valid_rows)

        before = len(clean_df)
        clean_df = clean_df.drop_duplicates()
        duplicates = before - len(clean_df)

        if duplicates:
            print(f"Duplicate rows removed: {duplicates}")

        print(f"\nValid rows: {len(clean_df)}")

        return clean_df

    except FileNotFoundError:
        print("Error: CSV file not found.")
        return pd.DataFrame()

    except Exception as e:
        print("Error:", e)
        return pd.DataFrame()


def show_summary(df):
    if df.empty:
        print("No valid movie data available.")
        return

    average = df["Rating"].mean()
    maximum = df["Rating"].max()
    minimum = df["Rating"].min()

    top_movies = df[df["Rating"] == maximum]
    lowest_movies = df[df["Rating"] == minimum]

    print("\n========== MOVIE SUMMARY ==========")

    print(f"Average rating: {average:.2f}")

    for _, movie in top_movies.iterrows():
        print(f"Top rated: {movie['Movie']} ({movie['Rating']:.1f})")

    for _, movie in lowest_movies.iterrows():
        print(f"Lowest rated: {movie['Movie']} ({movie['Rating']:.1f})")

    print(f"Maximum rating: {maximum:.2f}")
    print(f"Minimum rating: {minimum:.2f}")

    print("===================================")


def genre_analysis(df):
    if df.empty:
        print("No valid movie data available.")
        return

    genre_average = df.groupby("Genre")["Rating"].mean()

    print("\n====== GENRE-WISE AVERAGE RATING ======")

    for genre, rating in genre_average.items():
        print(f"{genre}: {rating:.2f}")

    best_genre = genre_average.idxmax()

    print(f"\nBest genre: {best_genre}")

    print("\nDisplaying Genre-wise Average Rating chart...")

    genre_average.plot(kind="bar", title="Genre-wise Average Rating")

    plt.xlabel("Genre")
    plt.ylabel("Average Rating")
    plt.ylim(0, 10)
    plt.tight_layout()
    plt.show()


def show_histogram(df):
    if df.empty:
        return

    print("Displaying Movie Rating Histogram...")

    plt.hist(df["Rating"], bins=10, edgecolor="black")

    plt.title("Movie Rating Distribution")
    plt.xlabel("Movie Rating")
    plt.ylabel("Number of Movies")

    plt.tight_layout()
    plt.show()


def main():
    print("================================")
    print("      MOVIE RATING ANALYZER")
    print("================================")

    df = load_and_clean_data("movies.csv")

    if df.empty:
        print("No valid data to analyze.")
        return

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Summary")
        print("2. Genre-wise Average Rating")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_summary(df)
            show_histogram(df)

        elif choice == "2":
            genre_analysis(df)
            show_histogram(df)

        elif choice == "3":
            print("Thank you for using Movie Rating Analyzer!")
            break

        else:
            print("Invalid choice! Please enter 1, 2 or 3.")


if __name__ == "__main__":
    main()