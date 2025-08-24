from fastapi import FastAPI
import uvicorn
from house_app.API import property, review, auth, predict
from house_app.admin.views import setup_admin

house_app = FastAPI()

house_app.include_router(property.property_router)
house_app.include_router(review.reviews_router)
house_app.include_router(auth.auth_router)
house_app.include_router(predict.predict_router)

setup_admin(house_app)

if __name__ == '__main__':
    uvicorn.run(house_app , host='127.0.0.1' , port = 8000)
