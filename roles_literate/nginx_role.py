import marimo as mo


def get_nginx_tasks(port, server_name):
    """
    Nginxを構築するためのタスクリストを返す関数
    """

    # Task: Install Nginx
    install_task = {
        "name": "Install Nginx",
        "apt": {"name": "nginx", "state": "latest"},
    }

    # Task: Config
    conf_content = f"server {{ listen {port}; server_name {server_name}; }}"
    config_task = {
        "name": "Configure Nginx",
        "copy": {"content": conf_content, "dest": "/etc/nginx/sites-available/default"},
    }

    return [install_task, config_task]


if __name__ == "__main__":
    mo.md("# Nginx Role Definition Module")
