from flask import Flask

# Repository
from repository.in_memory_repo import InMemoryActivityRepository

# Services
from services.activity_service import ActivityService
from services.insight_service import InsightService

# API Blueprints
from api.activities import activities_bp, init_routes as activities_routes
from api.dashboard import dashboard_bp, init_routes as dashboard_routes
from api.insights import insights_bp, init_routes as insights_routes


def create_app():
    app = Flask(__name__)

    # Initialize repository
    repo = InMemoryActivityRepository()

    # Initialize services
    activity_service = ActivityService(repo)
    insight_service = InsightService(repo)

    # Initialize routes with dependency injection
    activities_routes(activity_service)
    dashboard_routes(activity_service)
    insights_routes(insight_service)

    # Register blueprints
    app.register_blueprint(activities_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(insights_bp)

    # Optional health/root endpoint
    @app.route("/")
    def health():
        return {
            "service": "Life Design Dashboard API",
            "status": "running"
        }

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
