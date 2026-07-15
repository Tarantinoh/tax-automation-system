import subprocess
import sys
from pathlib import Path

def run_script(script_name):
    """Run a Python script and print output"""
    print(f"\n{'='*50}")
    print(f"▶️ Running {script_name}...")
    print('='*50)
    
    result = subprocess.run(
        [sys.executable, script_name],
        cwd=Path(__file__).parent,
        capture_output=False
    )
    
    return result.returncode == 0

def main():
    print("🚀 TAX AUTOMATION SYSTEM v1.0")
    print("=" * 50)
    
    scripts = [
        "data_generator.py",
        "data_processor.py",
        "dashboard_generator.py",
        "email_sender.py"
    ]
    
    for script in scripts:
        if not run_script(script):
            print(f"❌ Failed at {script}")
            sys.exit(1)
    
    print("\n" + "=" * 50)
    print("✅ ALL TASKS COMPLETE!")
    print("=" * 50)
    print("📁 Check the output folder for results")

if __name__ == "__main__":
    main()