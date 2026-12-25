# -*- coding: utf-8 -*-
"""
GitHub 发布辅助脚本（回填链接 + 配置 remote + 推送）

前置条件（需本人完成一次）：
  1. 注册 GitHub：https://github.com/signup
  2. 新建公开仓库：treasury-yield-dashboard（不要勾选 README/.gitignore/License）
  3. 在 Settings → Pages → Source 选 main / root → Save，启用 Pages
  4. 生成 Personal Access Token（Settings → Developer settings → Personal access tokens →
     Tokens(classic) → Generate new token，勾选 repo），推送时用它当密码

用法：
  python scripts/publish.py <你的GitHub用户名>
  python scripts/publish.py <你的GitHub用户名> --no-push   # 只回填链接并提交，不推送
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUBMISSION = Path(r"C:/Users/lenovo/Downloads/期中提交材料")
REPO_NAME = "treasury-yield-dashboard"
PLACEHOLDERS = ["<用户名>", "&lt;用户名&gt;"]


def run(cmd, cwd=ROOT):
    print("+", " ".join(cmd))
    r = subprocess.run(cmd, cwd=cwd, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(f"[失败] 退出码 {r.returncode}")
        sys.exit(r.returncode)


def fill_links(username: str):
    repo_url = f"https://github.com/{username}/{REPO_NAME}"
    pages_url = f"https://{username}.github.io/{REPO_NAME}/"
    changed = []
    for base in [ROOT, SUBMISSION]:
        if not base.exists():
            continue
        for p in base.rglob("*"):
            if not p.is_file() or ".git" in p.parts or p.suffix.lower() in {".png", ".jpg", ".csv", ".zip"}:
                continue
            try:
                s = p.read_text(encoding="utf-8")
            except (UnicodeDecodeError, OSError):
                continue
            new = s
            for ph in PLACEHOLDERS:
                new = new.replace(ph, username)
            if new != s:
                p.write_text(new, encoding="utf-8")
                changed.append(str(p.relative_to(base)))
    print(f"已回填 {len(changed)} 个文件的链接：")
    for c in changed:
        print("  -", c)
    print("仓库链接：", repo_url)
    print("看板链接：", pages_url)


def main():
    if len(sys.argv) < 2:
        sys.exit("用法：python scripts/publish.py <你的GitHub用户名> [--no-push]")
    username = sys.argv[1].strip()
    no_push = "--no-push" in sys.argv
    if not username or "<" in username:
        sys.exit("用户名不合法，请传纯 GitHub 用户名，例如：python scripts/publish.py zhangsan")

    fill_links(username)
    run(["git", "add", "-A"])
    # 有变更才提交
    r = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=ROOT)
    if r.returncode != 0:
        run(["git", "commit", "-m", "docs: 回填 GitHub 仓库与 Pages 真实链接"])
    else:
        print("仓库无新增变更，跳过提交")

    repo_url = f"https://github.com/{username}/{REPO_NAME}.git"
    remote = subprocess.run(["git", "remote", "get-url", "origin"], cwd=ROOT, capture_output=True, text=True)
    if remote.returncode == 0:
        run(["git", "remote", "set-url", "origin", repo_url])
    else:
        run(["git", "remote", "add", "origin", repo_url])

    if no_push:
        print("已配置 remote，未推送。执行 git push -u origin main 即可推送。")
        return

    print("\n即将推送到 GitHub；若弹出凭据提示：")
    print("  Username: 填 GitHub 用户名")
    print("  Password: 填 Personal Access Token（不是登录密码）")
    run(["git", "push", "-u", "origin", "main"])
    print("\n完成！若已开启 Pages，约 1 分钟后访问：")
    print(f"  https://{username}.github.io/{REPO_NAME}/")


if __name__ == "__main__":
    main()
