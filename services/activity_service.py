class ActivityService:
    def __init__(self,repo):
        self.repo =repo

    def log_activity(self,activity):
        self.repo.add(activity)

    def goal_summary(self,goal_id):
        activities =self.repo.get_by_goal(goal_id)

        return{
            "goal_id":goal_id,
            "total_activities": len(activities),
            "total_value": sum(a.value for a in activities),
            "activities" :[a.dict() for a in activities]

        }