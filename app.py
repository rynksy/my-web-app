from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
import redis
import os

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'postgresql://user:pass@db:5432/visits')
db = SQLAlchemy(app)
redis_client = redis.Redis(host=os.environ.get('REDIS_HOST', 'redis'), port=6379)

class Visit(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    count = db.Column(db.Integer, default=0)

@app.route('/')
def index():
    visit = Visit.query.first()
    if not visit:
        visit = Visit(count=0)
        db.session.add(visit)
    visit.count += 1
    db.session.commit()
    redis_client.set('visit_count', visit.count)
    return render_template('index.html', count=visit.count)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
