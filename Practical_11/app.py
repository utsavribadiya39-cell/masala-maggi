from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///library.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

# One-to-many: Author -> Books
class Author(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    books = db.relationship("Book", backref="author", lazy=True)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    author_id = db.Column(db.Integer, db.ForeignKey("author.id"))

# Many-to-many: Students <-> Courses
enrollment = db.Table(
    "enrollment",
    db.Column("student_id", db.Integer, db.ForeignKey("student.id")),
    db.Column("course_id", db.Integer, db.ForeignKey("course.id"))
)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    courses = db.relationship(
        "Course", secondary=enrollment, backref=db.backref("students", lazy=True)
    )

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))

with app.app_context():
    db.drop_all()
    db.create_all()

    author = Author(name="R. K. Narayan")
    author.books = [Book(title="Malgudi Days"), Book(title="The Guide")]

    python_course = Course(title="Python")
    flask_course = Course(title="Flask")
    john = Student(name="John", courses=[python_course, flask_course])
    alice = Student(name="Alice", courses=[flask_course])

    db.session.add_all([author, john, alice])
    db.session.commit()

    print("--- One-to-Many ---")
    print("Books by", author.name, "->", [b.title for b in author.books])
    guide = Book.query.filter_by(title="The Guide").first()
    print("Author of", guide.title, "->", guide.author.name)

    print("\n--- Many-to-Many ---")
    for student in Student.query.all():
        print(student.name, "is enrolled in", [c.title for c in student.courses])
    for course in Course.query.all():
        print(course.title, "has students", [s.name for s in course.students])

if __name__ == "__main__":
    app.run(debug=True)
