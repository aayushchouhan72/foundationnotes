from ui.console_ui import ConsoleUI

try:
    ConsoleUI().run()
except KeyboardInterrupt:
    print("\nApplication closed.")
