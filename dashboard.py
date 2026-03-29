import marimo

__generated_with = "0.21.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    from app.common_tasks import run_ansible_play
    from roles_literate.nginx_role import get_nginx_tasks

    return get_nginx_tasks, mo, run_ansible_play


@app.cell(hide_code=True)
def _(mo):
    mo.md("""
    # 🌐 インフラ統合管理ダッシュボード
    """)
    return


@app.cell(hide_code=True)
def _(mo, ssh_user, host, port):
    mo.md(f"""
    ## 📖 適用されるシナリオ

    1. SSH で `{ssh_user.value}@{host.value}` に接続します。
    2. パッケージマネージャを更新します。
    3. ポート `{port.value}` で待機するNginx設定を生成します。
    4. サービスを再起動して設定を反映します。
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    host = mo.ui.text(value="target-node", label="対象ホスト")
    ssh_user = mo.ui.text(value="ansible", label="SSHユーザー")
    ssh_pass = mo.ui.text(value="ansible", kind="password", label="SSHパスワード")
    port = mo.ui.number(start=80, stop=8080, value=80, label="ポート")
    sudo_pass = mo.ui.text(kind="password", label="Sudoパスワード")
    run_btn = mo.ui.run_button(label="デプロイ開始")

    mo.vstack(
        [
            mo.md("### 構成設定"),
            host,
            ssh_user,
            ssh_pass,
            port,
            sudo_pass,
            run_btn,
        ]
    )
    return host, port, run_btn, ssh_pass, ssh_user, sudo_pass


@app.cell(hide_code=True)
def _(
    get_nginx_tasks,
    host,
    mo,
    port,
    run_ansible_play,
    run_btn,
    ssh_pass,
    ssh_user,
    sudo_pass,
):
    if not run_btn.value:
        mo.md("デプロイ開始ボタンを押すと Ansible を実行します。")
    else:
        tasks = get_nginx_tasks(port.value, host.value)

        with mo.status.spinner(title="Ansible実行中..."):
            result = run_ansible_play(
                host.value,
                tasks,
                ssh_user=ssh_user.value,
                ssh_pass=ssh_pass.value or None,
                become_pass=sudo_pass.value or None,
            )

        stdout = result.stdout.read() if hasattr(result.stdout, "read") else str(result.stdout)

        if result.status == "successful":
            mo.md("### ✅ 正常に完了しました")
        else:
            mo.md(f"### ❌ 失敗しました\n\n{mo.plain_text(stdout)}")
    return


if __name__ == "__main__":
    app.run()
