import subprocess
import sys

def create_migration():
    print("Creating database migration for documents table...")
    result = subprocess.run(
        [sys.executable, "-m", "alembic", "revision", "--autogenerate", "-m", "create_documents_table"],
        capture_output=True,
        text=True
    )
    
    print(result.stdout)
    if result.stderr:
        print(result.stderr)
    
    if result.returncode == 0:
        print("\n✓ Migration created successfully!")
        print("\nTo apply the migration, run:")
        print("  alembic upgrade head")
    else:
        print("\n✗ Failed to create migration")
        sys.exit(1)

if __name__ == "__main__":
    create_migration()
