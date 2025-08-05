from flask import Flask, render_template, request, redirect, url_for, make_response
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import csv
import io

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todos.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    todos = Todo.query.order_by(Todo.created_at.desc()).all()
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add():
    content = request.form['content']
    if content:
        new_task = Todo(content=content)
        db.session.add(new_task)
        db.session.commit()
    return redirect(url_for('index'))

@app.route('/delete/<int:id>')
def delete(id):
    task = Todo.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    task = Todo.query.get_or_404(id)
    updated_content = request.form[f'content_{id}']
    task.content = updated_content
    db.session.commit()
    return redirect(url_for('index'))
@app.route('/export_csv')
def export_csv():
    todos = Todo.query.order_by(Todo.created_at.desc()).all()

    # Create CSV in memory
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['ID', 'Task', 'Created At'])

    for todo in todos:
        writer.writerow([todo.id, todo.content, todo.created_at.strftime("%Y-%m-%d %H:%M:%S")])

    # Return CSV as response
    response = make_response(output.getvalue())
    response.headers['Content-Disposition'] = 'attachment; filename=todo_list.csv'
    response.headers['Content-type'] = 'text/csv'
    return response

@app.route('/thankyou')
def thank_you():
    return "<h2 style='text-align:center; margin-top: 50px;'>✅ CSV exported successfully! <br>🙏 Thank you!</h2>"
    
if __name__ == "__main__":
    app.run(debug=True)
