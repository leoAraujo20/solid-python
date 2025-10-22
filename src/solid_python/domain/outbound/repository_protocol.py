from abc import ABC, abstractmethod

class GetRepository(ABC):
    @abstractmethod
    def get(self, repo_id: str):
        pass

class GetAllRepositories(ABC):
    @abstractmethod
    def get_all(self):
        pass

class UpdateRepository(ABC):
    @abstractmethod
    def update(self, repo_id: str, data: dict):
        pass

class DeleteRepository(ABC):
    @abstractmethod
    def delete(self, repo_id: str):
        pass

class CreateRepository(ABC):
    @abstractmethod
    def create(self, data: dict):
        pass