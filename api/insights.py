from flask import Blueprint, jsonify

insights_bp = Blueprint("insights", __name__)

def init_routes(insight_service):

    @insights_bp.route("/insights/optimization", methods=["GET"])
    def insights():
        health_minutes = insight_service.weekly_health_minutes()

        return jsonify({
            "consistency_index": insight_service.consistency_index(),
            "wellness_warning": health_minutes < 150,
            "recommendation": insight_service.recommendation()
        })
