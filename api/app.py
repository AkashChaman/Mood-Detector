from backend.app import app

# Vercel Python serverless uses this WSGI/Flask app callable.
# App routes are defined in backend/app.py, and requests to /api/* are forwarded.


# However, if vercel requires a function handler, this can be added:
# def handler(request):
#     return app(request.environ, start_response)
