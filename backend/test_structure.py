import sys
from pathlib import Path

def check_file_exists(file_path: str) -> bool:
    return Path(file_path).exists()

def test_backend_structure():
    print("=" * 50)
    print("Backend Structure Verification")
    print("=" * 50)
    
    required_files = [
        "main.py",
        "run.py",
        "setup.py",
        "requirements.txt",
        "alembic.ini",
        ".env.example",
        
        "app/__init__.py",
        "app/core/__init__.py",
        "app/core/config.py",
        "app/core/logging.py",
        "app/core/security.py",
        "app/core/dependencies.py",
        
        "app/db/__init__.py",
        "app/db/database.py",
        
        "app/api/__init__.py",
        "app/api/v1/__init__.py",
        "app/api/v1/router.py",
        
        "app/middleware/__init__.py",
        "app/middleware/cors.py",
        "app/middleware/logging.py",
        "app/middleware/error_handler.py",
        
        "app/models/__init__.py",
        "app/models/base.py",
        
        "app/schemas/__init__.py",
        "app/schemas/base.py",
        
        "app/repositories/__init__.py",
        "app/repositories/base.py",
        
        "app/services/__init__.py",
        
        "app/utils/__init__.py",
        "app/utils/response.py",
        "app/utils/datetime.py",
        "app/utils/validators.py",
        
        "alembic/__init__.py",
        "alembic/env.py",
        "alembic/script.py.mako",
    ]
    
    missing_files = []
    existing_files = []
    
    for file_path in required_files:
        if check_file_exists(file_path):
            existing_files.append(file_path)
            print(f"✓ {file_path}")
        else:
            missing_files.append(file_path)
            print(f"✗ {file_path}")
    
    print("\n" + "=" * 50)
    print(f"Results: {len(existing_files)}/{len(required_files)} files present")
    print("=" * 50)
    
    if missing_files:
        print("\nMissing files:")
        for file in missing_files:
            print(f"  - {file}")
        return False
    else:
        print("\n✅ All required files present!")
        return True

if __name__ == "__main__":
    success = test_backend_structure()
    sys.exit(0 if success else 1)
