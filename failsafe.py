import psutil
import time

def emergency_stop(target_script_name):
    print(f"Initiating scan for rogue process: {target_script_name}...")
    terminated_count = 0

    # Scan through every single process currently running on your computer
    for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
        try:
            # Look specifically for Python processes
            if 'python' in proc.info['name'].lower() or 'node' in proc.info['name'].lower():
                cmdline = proc.info.get('cmdline')
                
                # Check if your specific script name is in the command line execution
                if cmdline and target_script_name in ' '.join(cmdline):
                    print(f"⚠️ TARGET ACQUIRED: {target_script_name} (PID: {proc.info['pid']})")
                    print("Executing hard kill command...")
                    
                    # The actual kill command - forces the OS to drop the process
                    proc.kill() 
                    terminated_count += 1
                    
        # Ignore processes that close during the scan or system processes we can't touch
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
            
    if terminated_count > 0:
        print(f"✅ Threat neutralized. {terminated_count} instance(s) terminated.")
    else:
        print(f"Stand down. No active instances of '{target_script_name}' were found.")

# --- EXECUTION ---
# Replace 'jarvis_main.py' with the actual file name of your assistant
if __name__ == "__main__":
    target = "real_agent.py" 
    emergency_stop(target)
    
    # Keeps the window open for a few seconds so you can read the output
    time.sleep(3)