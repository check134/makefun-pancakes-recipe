import os

LINE = (
    "Mix 1c flour,2tsp baking powder,1/2tsp soda,1tbsp sugar,pinch salt"
    "+1c buttermilk,1 egg,2tbsp melted butter till lumpy;rest 10min,"
    "fry med-hot in butter,flip when bubbles pop&stay open,1min-lumps=lift."
)


def main():
    assert "\n" not in LINE
    assert len(LINE) <= 200, len(LINE)
    out = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
