# /c:/Python314/server_management_console.py

# 1. Module-Level Variable (Global Scope)
SERVERS = {
    "Web_Alpha": "Online",
    "DB_Storage": "Offline",
    "Mail_Relay": "Online"
}


def display_menu():
    """Display the system menu."""
    print("\n========================================")
    print(">>> SYSADMIN MENU <<<")
    print("1. View All Servers")
    print("2. Change Server Status")
    print("3. Add New Server")
    print("4. Exit")
    print("========================================")


def show_status():
    """Display current status of all SERVERS."""
    print("\n--- CURRENT SERVER STATUS ---")
    for name, status in SERVERS.items():
        print(f"[{name}]: {status}")


def update_server():
    """Update a server's status if it exists."""
    server_name = input("Which server name?: ").strip()
    status = input("Enter new status: ").strip()
    
    if server_name in SERVERS:
        if status:
            SERVERS[server_name] = status
            print(f"Task: Setting {server_name} to {status}...")
        else:
            print("No status entered.")
    else:
        print("Error: Server not found.")


def add_server():
    """Prompt user to add a new server to SERVERS."""
    name = input("Enter new server name: ").strip()
    
    if name in SERVERS:
        print("Error: Server already exists.")
        return
    if not name:
        print("No name entered.")
        return

    status = input("Enter initial state: ").strip()
    if not status:
        status = 'Offline'
        
    SERVERS[name] = status
    print(f"Success: Added {name} as {status}.")


def exit_program():
    """Simple exit message."""
    print("Exiting System. Goodbye!")


JUMP_TABLE = {
    '1': show_status,
    '2': update_server,
    '3': add_server,
    '4': exit_program
}


def runCommand(command):
    """
    Selects and runs a command using the jump table.
    Simplifies logic by replacing nested if-elif blocks[cite: 610, 670].
    """
    action = JUMP_TABLE.get(command)
    if action:
        action()
    else:
        print("Invalid choice.")


def main():
    while True:
        display_menu()
        choice = input("Select an option (1-4): ").strip()
        
        runCommand(choice)
        
        if choice == '4':
            break


if __name__ == "__main__":
    main()