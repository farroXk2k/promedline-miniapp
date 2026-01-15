web: cd backend && gunicorn app:app --bind 0.0.0.0:$PORT
frontend: cd pro-med-line && npm run build && npm install -g serve && serve -s dist -l $PORT
