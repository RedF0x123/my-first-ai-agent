import datetime
import os

def create_note():
    date_str = datetime.datetime.now().strftime("%Y-%m-%d")
    filename = f"note_{date_str}.md"
    
    with open(filename, "w") as f:
        f.write(f"# Daily Note - {date_str}\n\nNotes for today:")
    
    print(f"Created {filename}")

if __name__ == "__main__":
    create_note()
