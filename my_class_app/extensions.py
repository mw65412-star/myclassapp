from flask_sqlalchemy import SQLAlchemy

# Singleton SQLAlchemy object to avoid circular imports
db = SQLAlchemy()
