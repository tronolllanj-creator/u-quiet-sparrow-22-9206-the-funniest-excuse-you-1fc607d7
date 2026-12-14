"""Write a funny oversleeping excuse to entry.txt."""
import os

LINE = "My six-year-old taped over the speaker because the alarm scared her stuffed bunny"

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    
    content = LINE + "\n"
    
    # Validate
    if not (1 <= len(content) <= 120 and content.strip() and content.count(chr(10)) == 1):
        raise ValueError("Content validation failed")
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
    
    print("oversleep excuse shipped:", len(LINE), "chars")

if __name__ == "__main__":
    main()
