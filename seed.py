from app import create_app, db
from app.models import User, Project

app = create_app()

def seed_data():
    with app.app_context():
        # Create Admin User
        if not User.query.filter_by(username='admin').first():
            user = User(username='admin')
            user.set_password('password123') # Change this in production
            db.session.add(user)
            print("Admin user created.")

        # Create Sample Project
        if not Project.query.first():
            project = Project(
                title='Sample Project',
                description='This is a sample project to demonstrate the portfolio.',
                technology='Python, Flask, SQLAlchemy',
                image_url='https://via.placeholder.com/300',
                link_url='https://movie-booking-two-murex.vercel.app/'
            )
            db.session.add(project)
            print("Sample project created.")

        db.session.commit()
        print("Database seeded successfully.")

if __name__ == '__main__':
    seed_data()
