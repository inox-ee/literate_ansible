import ansible_runner


def run_ansible_play(
    hosts,
    tasks,
    ssh_user="ansible",
    ssh_pass=None,
    become_pass=None,
):
    inventory = {
        "all": {
            "hosts": {
                hosts: {
                    "ansible_user": ssh_user,
                    "ansible_python_interpreter": "/usr/bin/python3",
                },
            }
        }
    }

    if ssh_pass:
        inventory["all"]["hosts"][hosts]["ansible_password"] = ssh_pass

    inventory["all"]["hosts"][hosts]["ansible_ssh_common_args"] = (
        "-o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null"
    )

    playbook = [
        {
            "hosts": hosts,
            "tasks": tasks,
            "become": True,
        }
    ]

    return ansible_runner.run(
        playbook=playbook,
        inventory=inventory,
        envvars={"ANSIBLE_HOST_KEY_CHECKING": "False"},
        extravars={"ansible_become_password": become_pass} if become_pass else {},
    )
