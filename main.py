from src.dq_analyzer.loader import DataLoader as dl
def main():
    try:
        dl.load_csv("asd")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    main()
