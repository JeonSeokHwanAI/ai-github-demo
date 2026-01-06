from typing import List, Optional

from todo_models import Todo


class TodoStore:
    def __init__(self) -> None:
        self._todos: List[Todo] = []
        self._next_id = 1

    def add(self, title: str) -> Todo:
        todo = Todo(id=self._next_id, title=title.strip(), completed=False)
        self._todos.append(todo)
        self._next_id += 1
        return todo

    def list_all(self) -> List[Todo]:
        return list(self._todos)

    def mark_completed(self, todo_id: int) -> Optional[Todo]:
        todo = self._find(todo_id)
        if todo:
            todo.completed = True
        return todo

    def delete(self, todo_id: int) -> Optional[Todo]:
        todo = self._find(todo_id)
        if not todo:
            return None
        self._todos = [t for t in self._todos if t.id != todo_id]
        return todo

    def _find(self, todo_id: int) -> Optional[Todo]:
        return next((todo for todo in self._todos if todo.id == todo_id), None)
