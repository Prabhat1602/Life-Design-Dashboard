from datetime import datetime, timedelta

class InsightService:
    def __init__(self, repo):
        self.repo = repo

    def consistency_index(self):
        """
        Calculates consistency based on consecutive active days.
        Returns a value between 0.0 and 1.0
        """
        activities = self.repo.get_all()

        # Extract unique activity dates
        dates = sorted({activity.timestamp.date() for activity in activities})

        if len(dates) < 2:
            return 0.0

        consecutive_days = 0
        for i in range(1, len(dates)):
            if dates[i] - dates[i - 1] == timedelta(days=1):
                consecutive_days += 1

        return round(consecutive_days / (len(dates) - 1), 2)

    def weekly_health_minutes(self):
        """
        Calculates total health activity minutes in the last 7 days.
        """
        one_week_ago = datetime.utcnow() - timedelta(days=7)

        return sum(
            activity.value
            for activity in self.repo.get_all()
            if activity.activity_type == "Health"
            and activity.timestamp >= one_week_ago
        )

    def recommendation(self):
        """
        Generates a growth recommendation based on activity balance.
        """
        learning_minutes = sum(
            activity.value
            for activity in self.repo.get_all()
            if activity.activity_type == "Learning"
        )

        health_minutes = sum(
            activity.value
            for activity in self.repo.get_all()
            if activity.activity_type == "Health"
        )

        if learning_minutes > 300 and health_minutes < 150:
            return (
                "You are learning heavily but neglecting physical wellness. "
                "Consider rebalancing your growth plan."
            )

        return "Your growth plan appears balanced."
