import time
import psutil
import os
from datetime import datetime
import random

# Color codes for terminal output
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    END = '\033[0m'

    @staticmethod
    def random_color():
        colors = [Colors.RED, Colors.GREEN, Colors.YELLOW, 
                 Colors.BLUE, Colors.PURPLE, Colors.CYAN]
        return random.choice(colors)

def get_cpu_usage():
    """Get real CPU usage percentage"""
    return psutil.cpu_percent(interval=1)

def get_process_emoji(name):
    """Return appropriate emoji for different process types"""
    name = name.lower()
    if "kernel" in name: return "🖥️"
    elif "chrome" in name: return "🌐"
    elif "python" in name: return "🐍"
    elif "firefox" in name: return "🦊"
    elif "safari" in name: return "🌍"
    elif "terminal" in name: return "💻"
    elif "finder" in name: return "📂"
    elif "launch" in name: return "🚀"
    elif "log" in name: return "📝"
    elif "user" in name: return "👤"
    elif "system" in name: return "⚙️"
    elif "window" in name: return "🪟"
    elif "core" in name: return "🔵"
    elif "audio" in name: return "🔊"
    elif "network" in name: return "📡"
    elif "brave" in name: return "✈︎"
    else: return "⚙️"

def get_active_processes():
    """Get top 5 active processes with CPU usage"""
    processes = []
    for proc in psutil.process_iter(['name', 'cpu_percent']):
        try:
            name = proc.info['name'] or "Unknown"
            cpu = float(proc.info['cpu_percent'] or 0)
            
            if name.lower() == "system idle process":
                continue
                
            emoji = get_process_emoji(name)
            processes.append((emoji, name, cpu))
            
            if len(processes) > 50:
                break
                
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            continue
    
    return sorted(processes, key=lambda x: x[2], reverse=True)[:5]

def display_visual_cpu(cpu_percent):
    """Color-coded visual representation of CPU usage"""
    bars = "▁▂▃▄▅▆▇█"
    index = min(int(cpu_percent / 15), 6)
    if cpu_percent < 30:
        color = Colors.GREEN
    elif cpu_percent < 70:
        color = Colors.YELLOW
    else:
        color = Colors.RED
    return f"{color}{bars[index]} {cpu_percent:.1f}%{Colors.END}"

def display_history_graph(readings):
    """Colorful ASCII graph of CPU history with different colors for each block"""
    max_height = 10
    graph = []
    color_cycle = [Colors.RED, Colors.GREEN, Colors.YELLOW, 
                  Colors.BLUE, Colors.PURPLE, Colors.CYAN]
    
    for i, value in enumerate(readings):
        if value > 0:
            height = min(int((value / 100) * max_height), max_height)
            color = color_cycle[i % len(color_cycle)]
            blocks = "".join([f"{color}█{Colors.END}" for _ in range(height)])
            graph.append(f"▏{blocks} {value:.0f}%")
    return "\n".join(graph[-10:])

def main():
    history_size = 10
    cpu_history = [0.0] * history_size
    current_index = 0
    
    print(f"\n{Colors.BLUE}{'='*40}{Colors.END}")
    print(f"{Colors.PURPLE}💻 SIMPLE SYSTEM MONITOR{Colors.END}".center(46))
    print(f"{Colors.BLUE}{'='*40}{Colors.END}\n")
    print("Press Ctrl+C to exit\n")

    try:
        while True:
            cpu = get_cpu_usage()
            processes = get_active_processes()
            current_time = datetime.now().strftime("%H:%M:%S")
            
            cpu_history[current_index] = cpu
            
            os.system('cls' if os.name == 'nt' else 'clear')
            
            print(f"{Colors.BLUE}{'='*40}{Colors.END}")
            print(f"🕒 {current_time} | CPU: {display_visual_cpu(cpu)}")
            print(f"{Colors.BLUE}{'='*40}{Colors.END}\n")
            
            print(f"{Colors.GREEN}🔍 ACTIVE PROCESSES (Top 5 by CPU):{Colors.END}")
            if processes:
                for emoji, name, percent in processes:
                    visual = display_visual_cpu(percent)
                    print(f"  {emoji} {name[:18]:<20} {visual}")
            else:
                print("  No active processes found")
            
            print(f"\n{Colors.GREEN}📈 CPU HISTORY:{Colors.END}")
            print(display_history_graph(cpu_history))
            
            current_index = (current_index + 1) % history_size
            time.sleep(1.5)
            
    except KeyboardInterrupt:
        print(f"\n{Colors.BLUE}{'='*40}{Colors.END}")
        print(f"{Colors.PURPLE}🚦 MONITORING STOPPED{Colors.END}".center(46))
        print(f"{Colors.BLUE}{'='*40}{Colors.END}\n")

if __name__ == "__main__":
    main()