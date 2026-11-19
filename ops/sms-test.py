#!/usr/bin/env python3
"""按业务模板逐个发测试短信，并打印每个模板的真实结果。

后台页面只能一个个点，且失败时只弹一句提示。这个脚本一次跑完全部模板，
把「模板 CODE / 发送结果 / 阿里云返回的错误」列出来，方便核对模板是否
真的申请下来了。

用法：
    ANCHOR_ADMIN_PASSWORD='...' python3 ops/sms-test.py --email you@example.com
    python3 ops/sms-test.py --email you@example.com --base http://127.0.0.1:8000
    python3 ops/sms-test.py --email you@example.com --only login,refund

密码也可用 --password 传，或用交互式输入。只需要标准库。
"""

from __future__ import annotations

import argparse
import getpass
import http.cookiejar
import json
import os
import sys
import urllib.error
import urllib.request

DEFAULT_BASE = "https://hostbox.virtheart.com"
DEFAULT_TO = "19288304637"
CSRF_COOKIE = "anchor_admin_csrf"


class ApiError(RuntimeError):
    def __init__(self, status: int, detail: str) -> None:
        super().__init__(detail)
        self.status = status
        self.detail = detail


class Client:
    def __init__(self, base: str) -> None:
        self.base = base.rstrip("/")
        self.jar = http.cookiejar.CookieJar()
        self.opener = urllib.request.build_opener(
            urllib.request.HTTPCookieProcessor(self.jar)
        )

    def cookie(self, name: str) -> str | None:
        for item in self.jar:
            if item.name == name:
                return item.value
        return None

    def request(self, method: str, path: str, payload: dict | None = None) -> dict:
        data = None
        headers = {"Accept": "application/json"}
        if payload is not None:
            data = json.dumps(payload).encode()
            headers["Content-Type"] = "application/json"
        token = self.cookie(CSRF_COOKIE)
        if token:
            headers["X-CSRF-Token"] = token
        req = urllib.request.Request(
            f"{self.base}{path}", data=data, headers=headers, method=method
        )
        try:
            with self.opener.open(req, timeout=20) as resp:
                body = resp.read()
                return json.loads(body) if body else {}
        except urllib.error.HTTPError as exc:
            raw = exc.read().decode(errors="replace")
            try:
                detail = json.loads(raw).get("detail", raw)
            except json.JSONDecodeError:
                detail = raw
            if isinstance(detail, list):
                detail = json.dumps(detail, ensure_ascii=False)
            raise ApiError(exc.code, str(detail)) from None
        except urllib.error.URLError as exc:
            raise ApiError(0, f"无法连接 {self.base}：{exc.reason}") from None


def login(client: Client, email: str, password: str) -> dict:
    return client.request(
        "POST", "/api/admin/auth/login", {"email": email, "password": password}
    )


def print_config(view: dict) -> list[dict]:
    templates = view.get("templates") or []
    ready = sum(1 for t in templates if (t.get("code") or "").strip())
    print(f"短信开关：{'开' if view.get('enabled') else '关'}")
    print(f"签名：{view.get('sign_name')}")
    key_id = view.get("access_key_id") or ""
    shown = f"{key_id[:6]}…{key_id[-4:]}" if len(key_id) > 12 else (key_id or "未填")
    secret = "已保存" if view.get("secret_set") else "未填"
    print(f"AccessKeyId：{shown}    Secret：{secret}")
    print(f"已配置模板：{ready} / {len(templates)}")
    print("")
    return templates


def main() -> int:
    parser = argparse.ArgumentParser(description="逐个模板发送测试短信")
    parser.add_argument("--base", default=DEFAULT_BASE, help="后端地址")
    parser.add_argument("--email", required=True, help="后台管理员邮箱")
    parser.add_argument("--password", help="管理员密码，缺省读环境变量或交互输入")
    parser.add_argument("--to", default=DEFAULT_TO, help="接收测试短信的手机号")
    parser.add_argument("--only", help="只测这些模板，逗号分隔，如 login,refund")
    args = parser.parse_args()

    password = args.password or os.environ.get("ANCHOR_ADMIN_PASSWORD")
    if not password:
        password = getpass.getpass("管理员密码: ")

    only = {item.strip() for item in args.only.split(",")} if args.only else None

    client = Client(args.base)
    try:
        login(client, args.email, password)
    except ApiError as exc:
        print(f"登录失败（{exc.status}）：{exc.detail}", file=sys.stderr)
        return 2

    try:
        view = client.request("GET", "/api/admin/settings/sms")
    except ApiError as exc:
        print(f"读取短信设置失败（{exc.status}）：{exc.detail}", file=sys.stderr)
        return 2

    templates = print_config(view)
    targets = [
        t for t in templates if only is None or t.get("key") in only
    ]
    if not targets:
        print("没有要测试的模板", file=sys.stderr)
        return 2

    rows: list[tuple[str, str, str, str]] = []
    for item in targets:
        key = item.get("key", "")
        label = item.get("label", key)
        code = (item.get("code") or "").strip() or "未配置"
        if not (item.get("code") or "").strip():
            rows.append((key, label, code, "跳过：模板 CODE 未配置"))
            continue
        try:
            result = client.request(
                "POST", "/api/admin/settings/sms/test", {"to": args.to, "template": key}
            )
            rows.append((key, label, code, result.get("message") or "已发送"))
        except ApiError as exc:
            detail = exc.detail
            if len(detail) > 180:
                detail = f"{detail[:180]}…"
            rows.append((key, label, code, f"[{exc.status}] {detail}"))

    print(f"测试号码：{args.to}\n")
    widths = [max(len(str(r[i])) for r in rows + [("模板", "场景", "CODE", "结果")])
              for i in range(4)]
    header = ("模板", "场景", "CODE", "结果")
    line = "  ".join(str(header[i]).ljust(widths[i]) for i in range(4))
    print(line)
    print("-" * len(line))
    for row in rows:
        print("  ".join(str(row[i]).ljust(widths[i]) for i in range(4)))

    failed = [r for r in rows if r[3].startswith("[") or r[3].startswith("跳过")]
    print("")
    if failed:
        print(f"{len(rows) - len(failed)} 个成功，{len(failed)} 个失败")
        return 1
    print(f"全部 {len(rows)} 个模板发送成功")
    return 0


if __name__ == "__main__":
    sys.exit(main())
