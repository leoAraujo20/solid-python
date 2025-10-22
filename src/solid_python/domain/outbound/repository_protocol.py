from abc import ABC, abstractmethod

from typing import Generic, TypeVar

T = TypeVar("T")

class GetRepository(ABC, Generic[T]):
    @abstractmethod
    def get(self, repo_id: str) -> T:
        pass

class GetAllRepositories(ABC, Generic[T]):
    @abstractmethod
    def get_all(self) -> list[T]:
        pass

class UpdateRepository(ABC, Generic[T]):
    @abstractmethod
    def update(self, repo_id: str, data: T):
        pass

class DeleteRepository(ABC, Generic[T]):
    @abstractmethod
    def delete(self, repo_id: str):
        pass

class CreateRepository(ABC, Generic[T]):
    @abstractmethod
    def create(self, data: T):
        pass


class CartRepositoryProtocol(
    ABC,
    GetRepository,
    UpdateRepository,
    DeleteRepository,
    CreateRepository,
):
    pass