from fastapi import FastAPI
from sqladmin import Admin
from house_app.db.database import engine
from house_app.db.models import UserProfile, Property, Reviews
from sqladmin import ModelView

class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]

class PropertyAdmin(ModelView, model=Property):
    column_list = [Property.id, Property.title]

class ReviewsAdmin(ModelView, model=Reviews):
    column_list = [Reviews.property, Reviews.author]

def setup_admin(app: FastAPI):
    admin = Admin(app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(PropertyAdmin)
    admin.add_view(ReviewsAdmin)
