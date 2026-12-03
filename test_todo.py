from todo import TodoManager

# Issue #1: Testar add_task
def test_add_task(tmp_path):
    test_file = tmp_path / "test_tasks.json"
    manager = TodoManager(str(test_file))

    manager.add_task("Estudar Git")

    assert len(manager.tasks) == 1
    assert manager.tasks[0]["description"] == "Estudar Git"
    assert manager.tasks[0]["done"] is False

# Issue #2: Testar list_tasks (captura o que é impresso no ecrã)
def test_list_tasks(tmp_path, capsys):
    test_file = tmp_path / "test_tasks.json"
    manager = TodoManager(str(test_file))
    manager.add_task("Fazer aula 12")

    manager.list_tasks()
    output = capsys.readouterr().out

    assert "Fazer aula 12" in output

# Issue #3: Testar mark_done
def test_mark_done(tmp_path):
    test_file = tmp_path / "test_tasks.json"
    manager = TodoManager(str(test_file))
    manager.add_task("Concluir tarefa")

    manager.mark_done(1)

    assert manager.tasks[0]["done"] is True

# Issue #4: Testar remove_task
def test_remove_task(tmp_path):
    test_file = tmp_path / "test_tasks.json"
    manager = TodoManager(str(test_file))
    manager.add_task("Apagar tarefa")

    manager.remove_task(1)

    assert len(manager.tasks) == 0
