import re

def main():
    print("Lane -> IP Generator")

    proxy = input("Enter proxy IP (example 10.137.81.1): ").strip()

    parts = proxy.split(".")
    if len(parts) != 4:
        print("Invalid proxy IP format.")
        return

    base = f"{parts[0]}.{parts[1]}.{parts[2]}"

    lanes_input = input("Enter lane numbers(example 1,2,3,4): ").strip()
    lanes = lanes_input.replace(",", " ").split()

    print("\n=== Results ===")  

    for x in lanes:
        digits = re.sub(r"\D", "", x)
        if not digits:
            continue
       
        n = int(digits)
        ip = f"{base}.{n + 10}"
        print(f"Lane {n:03d} -> {ip}")
    
    print("\nDone.")

if __name__ == "__main__":
    main()
