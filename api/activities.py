from flask import Blueprint, request,jsonify
from models.activity import Activity

activities_bp =Blueprint("activities",__name__)

def init_routes(activity_service):

    @activities_bp.route("/activities",methods=["POST"])
    def create_activity():
        data =request.get_json()

        activity =Activity(**data)

        activity_service.log_activity(activity)

        return jsonify({
            "message": "Activity logged successfully"
        }),201
    