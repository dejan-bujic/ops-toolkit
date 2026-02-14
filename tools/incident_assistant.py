import os
import re
import subprocess
from datetime import datetime

COPY_DEFAULT = True

INSTALL_PATH_DEFAULT = r"C:\deploy\IEM20189Install_POS_IEMAP03"


def extract_lane_numbers(text: str):
    t = text.lower()
    out = []

    # ranges like POS01-04
    for a, b in re.findall(r"(\d{1,3})\s*-\s*(\d{1,3})", text):
        a, b = int(a), int(b)
        out.extend(range(min(a, b), max(a, b) + 1))

    # single numbers like POS1 / SCO203 / "1,2,3"
    for n in re.findall(r"(?:pos|sco)?\s*(\d{1,3})", text.lower()):
        out.append(int(n))

    # unique preserve order
    seen = set()
    final = []
    for n in out:
        if 1 <= n <= 254 and n not in seen:
            seen.add(n)
            final.append(n)
 
    final.sort()
    return final


def lane_to_ip(base: str, lane: int) -> str:
    octet = lane + 10
    if octet > 254:
        raise ValueError(f"Lane {lane} makes invalid IP(last octet {octet})")
    return f"{base}.{octet}"

def build_psexec_commands(proxy_ip: str, lanes: list[int], install_path: str):
    parts = proxy_ip.split(".")
    base = ".".join(parts[:3])

    cmds = []
    for lane in lanes:
            ip = lane_to_ip(base, lane)
            cmds.append(f"psexec \\\\{ip} {install_path}")

    return cmds

def lane_label(n: int) -> str:
    return f"POS{n:03d}" if n < 100 else f"SCO{n:03d}"


def copy_to_clipboard_windows(text: str) -> bool:
    try:
        subprocess.run(["clip"], input=text, text=True, check=True)
        return True
    except Exception:
        return False


def ensure_reports_dir() -> str:
    path = os.path.join(os.getcwd(), "reports")
    os.makedirs(path, exist_ok=True)
    return path


def save_report(store: str, lanes: list[int], issues: str, commands_text: str) -> str:
    now = datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M")

    lanes_str = ", ".join([f"POS{n:03d}" if n < 100 else f"SCO{n:03d}" for n in lanes])

    report = (
        "Shift report\n"
        "==================\n"
        f"Date: {date_str}\n"
        f"Time: {time_str}\n\n"
        f"Store: {store}\n"
        f"Lanes completed: {lanes_str}\n"
        f"Issues: {issues}\n\n"
        "Commands:\n"
        f"{commands_text}\n"
    )

    reports_dir = ensure_reports_dir()
    filename = f"{date_str}_store_{store}.txt"
    full_path = os.path.join(reports_dir, filename)

    with open(full_path, "w", encoding="utf-8") as f:
        f.write(report)

    return full_path


def run():
    print("\n=== Incident Assistant (Teams -> PsExec) ===")

    proxy_ip = input("Enter proxy IP: ").strip()
    teams_text = input("Paste Teams message: ").strip()

    lanes = extract_lane_numbers(teams_text)
    if not lanes:
        print("No lanes detected.")
        return
    
    print("\nDetected lanes: ", lanes)
    confirm = input("Generate commands? (Y/n): ").strip().lower()

    if confirm == "n":
        print("Cancelled.")
        return

    install_path = input(f"Install path (Enter = default): ").strip() or INSTALL_PATH_DEFAULT

    commands = build_psexec_commands(proxy_ip, lanes, install_path)
    commands_text = "\n".join(commands)

    print("\n=== Commands ===")
    print(commands_text)
    print("\nDone.\n")

    if COPY_DEFAULT:
        ok = copy_to_clipboard_windows(commands_text)
        print("Clipboard:", "OK" if ok else "FAILED")
    else:
        do_copy = input("Copy to clipboard? (y/N): ").strip().lower() == "y"
        if do_copy:
            ok = copy_to_clipboard_windows(commands_text)
            print("Clipboard:", "OK" if ok else "FAILED")

    store = input("store (Enter to skip): ").strip()
    issues = "none"

    if store:
        issues = input("Issues (Enter for none): ").strip() or "none"
        do_report = input("Save report file? (Y/n): ").strip().lower()
        if do_report != "n":
            path = save_report(store, lanes, issues, commands_text)
            print(f"Saved report: {path}")

        append_history(store, proxy_ip, lanes, issues)
        print("History: logged.")
    else:
        print("History: skipped(no store).")


def ensure_logs_dir() -> str:
    path = os.path.join(os.getcwd(), "logs")
    os.makedirs(path, exist_ok=True)
    return path

def append_history(store: str, proxy_ip: str, lanes: list[int], issues: str):
    logs_dir = ensure_logs_dir()
    file_path = os.path.join(logs_dir, "history.csv")

    now = datetime.now()
    date_str = now.strftime('%Y-%m-%d')
    time_str = now.strftime("%H:%M")

    lanes_str = " ".join([f"{n:03d}" for n in lanes])

    file_exists = os.path.exists(file_path)
    with open(file_path, "a", encoding="utf-8") as f:
        if not file_exists:
            f.write("date,time,store,proxy_ip,lanes,issues\n")
            f.write(f"{date_str},{time_str},{store},{proxy_ip},{lanes_str},{issues}\n")

if __name__ == "__main__":
    run()



