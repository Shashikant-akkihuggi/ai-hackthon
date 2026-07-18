import sys
import subprocess
from pathlib import Path

def check_python_version():
    if sys.version_info < (3, 10):
        print("Error: Python 3.10 or higher is required")
        sys.exit(1)
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")

def install_dependencies():
    print("\nInstalling dependencies...")
    subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
    print("✓ Dependencies installed")

def create_directories():
    print("\nCreating directories...")
    directories = ["logs", "uploads"]
    for directory in directories:
        Path(directory).mkdir(exist_ok=True)
    print("✓ Directories created")

def check_env_file():
    print("\nChecking environment file...")
    env_file = Path(".env")
    if not env_file.exists():
        print("⚠ .env file not found. Copying from .env.example...")
        env_example = Path(".env.example")
        if env_example.exists():
            env_file.write_text(env_example.read_text())
            print("✓ .env file created from .env.example")
            print("⚠ Please update .env with your configuration")
        else:
            print("✗ .env.example not found")
    else:
        print("✓ .env file exists")

def main():
    print("=" * 50)
    print("IKIP Backend Setup")
    print("=" * 50)
    
    check_python_version()
    install_dependencies()
    create_directories()
    check_env_file()
    
    print("\n" + "=" * 50)
    print("Setup Complete!")
    print("=" * 50)
    print("\nNext steps:")
    print("1. Configure your .env file")
    print("2. Set up PostgreSQL database")
    print("3. Run: alembic upgrade head")
    print("4. Run: python run.py")

if __name__ == "__main__":
    main()
