# aidoc/api/v1/auth_api.py
from flask import Blueprint, request, jsonify

bp = Blueprint('auth_api', __name__, url_prefix='/api/v1/auth')

@bp.post('/login')
def login():
    # TODO: Implement authentication
    return jsonify({'message': 'Login endpoint - not implemented yet'}), 501