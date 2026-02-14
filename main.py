import sys

def show_menu():
    print("\n=== OPS TOOLKIT ===")
    print("1. Lane -> IP Generator")
    print("2. Incident Assistant (Teams -> PSExec)")
    print("q. Quit")

def main():
    while True:
        show_menu()
        choice = input("\nChoose tool: ").strip()

        if choice == "1":
            from tools.lane_ip_generator import main as lane_main
            lane_main()

        elif choice == "2":
            from tools.incident_assistant import run as incident_tool
            incident_tool()

        elif choice.lower() == "q":
            print("Exiting Ops Toolkit.")
            break

        else:
            print("invalid option.")


if __name__ == "__main__":
     main()
