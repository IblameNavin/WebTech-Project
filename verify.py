from app import create_app, db
from app.models import User, Project

app = create_app()

def verify():
    with app.app_context():
        print("Verifying Database...")
        user = User.query.filter_by(username='admin').first()
        if user:
            print(f"[PASS] Admin user found: {user.username}")
        else:
            print("[FAIL] Admin user not found.")

        projects = Project.query.all()
        if projects:
            print(f"[PASS] Found {len(projects)} projects.")
            for p in projects:
                print(f" - {p.title}")
        else:
            print("[FAIL] No projects found.")
            
        print("\nVerification Complete.")

if __name__ == '__main__':
    verify()
