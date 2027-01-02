from fastapi import FastAPI

app = FastAPI(
    title="SNOVA",
        description="Career Transformation Ecosystem",
            version="1.0.0"
            )

            @app.get("/")
            def home():
                return {
                        "message": "Welcome to SNOVA!",
                                "purpose": "Your Journey from Learning to Career."
                                    }