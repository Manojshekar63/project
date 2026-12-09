from fastapi import FastAPI, HTTPException

app = FastAPI()

users = {
    1: "Manoj",
    2: "Rahul"
}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    try:
        if user_id not in users:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        return {
            "user_id": user_id,
            "name": users[user_id]
        }

    except HTTPException as e:
        raise e
