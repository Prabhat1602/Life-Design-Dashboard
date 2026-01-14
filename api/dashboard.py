from flask import Blueprint, jsonify

dashboard_bp= Blueprint("dashboard", __name__)

def init_routes(activity_service):

    @dashboard_bp.route("/dashboard/<goal_id>", methods=["GET"])
    def dashboard(goal_id):
        summary =activity_service.goal_summary(goal_id)
        return jsonify(summary)