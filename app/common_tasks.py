import ansible_runner


def run_ansible_play(hosts, tasks, become_pass=None):
    playbook = [
        {
            "hosts": hosts,
            "tasks": tasks,
            "become": True if become_pass else False,
        }
    ]

    return ansible_runner.run(
        playbook=playbook,
        inventory=f"{hosts},",
        extravars={"ansible_become_password": become_pass} if become_pass else {},
    )
