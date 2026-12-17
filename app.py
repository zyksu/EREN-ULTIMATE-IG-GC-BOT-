import os
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from config import load_settings, save_settings
from db import init_db, get_stats
from bot import runtime, login, start_bot, stop_bot, set_gc

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "eren-ig-gc-bot-secret")

init_db()


@app.route("/")
def home():
    if session.get("logged_in"):
        return redirect(url_for("dashboard"))
    return render_template("login.html", error=None)


@app.route("/login", methods=["POST"])
def do_login():
    data = request.get_json(force=True)
    username = (data.get("username") or "").strip()
    password = (data.get("password") or "").strip()
    session_id = (data.get("session_id") or "").strip()
    gc_thread = (data.get("gc_thread_id") or "").strip()
    admin_user = (data.get("admin_username") or "").strip()

    if not session_id and not (username and password):
        return jsonify({"ok": False, "error": "session_id ya username+password do"}), 400

    res = login(username, password, session_id or None)
    if not res.get("ok"):
        return jsonify(res), 400

    s = load_settings()
    if gc_thread:
        s["gc_thread_id"] = gc_thread
        runtime.gc_thread_id = gc_thread
    if admin_user:
        s["admin_username"] = admin_user
    if res.get("user"):
        s["bot_user"] = res.get("user")
    save_settings(s)

    session["logged_in"] = True
    session["bot_user"] = res.get("user")
    return jsonify({"ok": True, "user": res.get("user")})


@app.route("/dashboard")
def dashboard():
    if not session.get("logged_in"):
        return redirect(url_for("home"))
    return render_template("dashboard.html")


@app.route("/api/config")
def api_config():
    if not session.get("logged_in"):
        return jsonify({"ok": False}), 401
    s = load_settings()
    return jsonify({
        "ok": True,
        "bot_user": session.get("bot_user", "") or s.get("bot_user", ""),
        "gc_thread_id": s.get("gc_thread_id", ""),
        "admin_username": s.get("admin_username", ""),
    })


@app.route("/api/save_config", methods=["POST"])
def api_save_config():
    if not session.get("logged_in"):
        return jsonify({"ok": False}), 401
    data = request.get_json(force=True)
    s = load_settings()
    bot_user = (data.get("bot_user") or "").strip()
    gc_id = (data.get("gc_thread_id") or "").strip()
    admin_user = (data.get("admin_username") or "").strip()

    s["bot_user"] = bot_user
    s["gc_thread_id"] = gc_id
    s["admin_username"] = admin_user
    save_settings(s)

    if gc_id:
        set_gc(gc_id)
    if bot_user:
        session["bot_user"] = bot_user

    return jsonify({"ok": True})


@app.route("/api/start", methods=["POST"])
def api_start():
    if not session.get("logged_in"):
        return jsonify({"ok": False}), 401
    return jsonify(start_bot())


@app.route("/api/stop", methods=["POST"])
def api_stop():
    if not session.get("logged_in"):
        return jsonify({"ok": False}), 401
    return jsonify(stop_bot())


@app.route("/api/status")
def api_status():
    if not session.get("logged_in"):
        return jsonify({"ok": False}), 401
    return jsonify({
        "ok": True,
        "running": runtime.running,
        "status": runtime.status_text,
        "stats": get_stats(),
    })


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))