import os

LINE = "I kept your 47 open tabs alive through three subway tunnels; 12% is just the plot twist where I finally get to be the victim."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
