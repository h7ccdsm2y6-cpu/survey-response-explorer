from cs50 import SQL

def main():
    db = SQL("sqlite:///favorites.db")

    while True:
        print("\n1. Exact-match count")
        print("2. Partial-name search")
        print("3. Top problems")
        print("4. Compare two problems")
        print("5. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            exact_match_count(db)
        elif choice == "2":
            partial_name_search(db)
        elif choice == "3":
            top_problems(db)
        elif choice == "4":
            compare_problems(db)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")

def exact_match_count(db):

    rows = db.execute(
        "SELECT COUNT(*) AS n FROM favorites WHERE problem = ?",
        input("What's the probem: ")
    )
    print(rows[0]["n"])

def partial_name_search(db):

    text = input("Give me text: ")
    rows = db.execute(
        "SELECT DISTINCT problem FROM favorites WHERE problem LIKE ?",
        f"%{text}%"
    )
    for row in rows:
        print(row["problem"])

def top_problems(db):

    limit = int(input("What is the limit: "))

    rows = db.execute("SELECT DISTINCT problem, COUNT(*) AS responses "
                      "FROM favorites GROUP BY problem ORDER BY responses DESC "
                       "LIMIT ?", limit)
    for row in rows:
        print(f"{row["problem"]}: {row["responses"]}")

def compare_problems(db):

    names = []
    counts = []

    for i in range(2):
           problem = input(f"What's the problem {i + 1}: ").strip()
           names.append(problem)

           rows = db.execute(
               "SELECT problem, COUNT(*) AS n FROM favorites "
                          "WHERE problem COLLATE NOCASE = ?", problem
                          )

           counts.append(rows[0]["n"])
    print(f"{names[0]}: {counts[0]}")
    print(f"{names[1]}: {counts[1]}")

    if counts[0] > counts[1]:
        print(f"{names[0]} has more responses.")
    elif counts[1] > counts[0]:
        print(f"{names[1]} has more responses.")
    else:
        print("Results are a tie.")

if __name__ == "__main__":
    main()



