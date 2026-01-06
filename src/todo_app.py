from todo_store import TodoStore


MENU_TEXT = (
    "1. 할 일 추가\n"
    "2. 할 일 목록 보기\n"
    "3. 할 일 완료 처리\n"
    "4. 할 일 삭제\n"
    "5. 종료"
)


def run_app():
    store = TodoStore()
    while True:
        print(MENU_TEXT)
        choice = input("메뉴 번호를 선택하세요: ").strip()

        if choice == "1":
            handle_add(store)
        elif choice == "2":
            handle_list(store)
        elif choice == "3":
            handle_complete(store)
        elif choice == "4":
            handle_delete(store)
        elif choice == "5":
            print("프로그램을 종료합니다.")
            break
        else:
            print("올바른 메뉴 번호를 입력하세요.\n")


def handle_add(store: TodoStore):
    title = input("할 일 제목을 입력하세요: ").strip()
    if not title:
        print("빈 제목은 추가할 수 없습니다.\n")
        return
    todo = store.add(title)
    print(f"추가 완료: [ ] {todo.id}: {todo.title}\n")


def handle_list(store: TodoStore):
    todos = store.list_all()
    if not todos:
        print("등록된 할 일이 없습니다.\n")
        return
    for todo in todos:
        mark = "x" if todo.completed else " "
        print(f"[{mark}] {todo.id}: {todo.title}")
    print()


def handle_complete(store: TodoStore):
    todo_id = _read_id_input("완료할 항목의 id를 입력하세요: ")
    if todo_id is None:
        return
    todo = store.mark_completed(todo_id)
    if not todo:
        print("해당 id의 할 일이 없습니다.\n")
        return
    print(f"완료 처리: [x] {todo.id}: {todo.title}\n")


def handle_delete(store: TodoStore):
    todo_id = _read_id_input("삭제할 항목의 id를 입력하세요: ")
    if todo_id is None:
        return
    todo = store.delete(todo_id)
    if not todo:
        print("해당 id의 할 일이 없습니다.\n")
        return
    print(f"삭제 완료: {todo.id}: {todo.title}\n")


def _read_id_input(prompt: str):
    raw = input(prompt).strip()
    if not raw:
        print("id를 입력하세요.\n")
        return None
    try:
        return int(raw)
    except ValueError:
        print("숫자 id를 입력하세요.\n")
        return None
