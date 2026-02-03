#!/usr/bin/env python3
"""
Daily Log Tool - Track daily activities and insights
"""
import json
from datetime import datetime
from pathlib import Path

class DailyLog:
    def __init__(self, log_dir="logs"):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        
    def get_today_file(self):
        today = datetime.now().strftime("%Y-%m-%d")
        return self.log_dir / f"{today}.json"
    
    def add_entry(self, category, content):
        log_file = self.get_today_file()
        
        # Load existing entries or start fresh
        if log_file.exists():
            with open(log_file, 'r') as f:
                data = json.load(f)
        else:
            data = {"date": datetime.now().strftime("%Y-%m-%d"), "entries": []}
        
        # Add new entry
        entry = {
            "time": datetime.now().strftime("%H:%M:%S"),
            "category": category,
            "content": content
        }
        data["entries"].append(entry)
        
        # Save
        with open(log_file, 'w') as f:
            json.dump(data, f, indent=2)
        
        return entry
    
    def show_today(self):
        log_file = self.get_today_file()
        if not log_file.exists():
            return "No entries for today yet."
        
        with open(log_file, 'r') as f:
            data = json.load(f)
        
        output = [f"\n📅 {data['date']}\n"]
        for entry in data['entries']:
            output.append(f"  [{entry['time']}] {entry['category']}: {entry['content']}")
        
        return "\n".join(output)

if __name__ == "__main__":
    import sys
    
    log = DailyLog()
    
    if len(sys.argv) == 1 or sys.argv[1] == "show":
        print(log.show_today())
    elif len(sys.argv) >= 3:
        category = sys.argv[1]
        content = " ".join(sys.argv[2:])
        entry = log.add_entry(category, content)
        print(f"✓ Added: [{entry['time']}] {category}: {content}")
    else:
        print("Usage:")
        print("  python daily-log.py show")
        print("  python daily-log.py <category> <content>")
        print("\nExample:")
        print("  python daily-log.py learning 'Explored git workflows'")
