# failsafe
An independent watchdog script that scans active system memory using psutil. It filters for your specific file name (e.g., real_agent.py). Once found, it grabs its Process ID (PID) and sends a high-priority kill command directly to the OS kernel. This instantly wipes the frozen program from RAM, stopping loops without permission.
