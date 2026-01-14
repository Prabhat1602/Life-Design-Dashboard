from abc import ABC, abstractmethod

class ActivityRepository(ABC):

    @abstractmethod
    def add(self,activity):
        pass

    @abstractmethod
    def get_by_goal(self,goal_id):
        pass

    @abstractmethod
    def get_all(self):
        pass