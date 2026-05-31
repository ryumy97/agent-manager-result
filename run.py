from app import create_app

app = create_app()

if __name__ == '__main__':
    # In a production environment, use a production-ready WSGI server like Gunicorn
    app.run(debug=True)
