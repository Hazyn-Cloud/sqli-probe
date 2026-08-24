from flask import Flask, request
import argparse

app = Flask(__name__)

@app.route('/sqli/')
def sqli_error():
    idx = request.args.get("id","1")
    # 模拟MySQL拼接，触发报错
    fake_sql = f"select * from user where id = {idx}"
    if "'" in idx:
        return "You have an error in your SQL syntax; check the manual that corresponds to your MySQL server version"
    return f"user id:{idx}, name:testuser"

@app.route('/bool/')
def sqli_bool():
    idx = request.args.get("id","1")
    if "1=1" in idx:
        return "hello user data content .........................ok"
    if "1=2" in idx:
        return "user not found"
    return f"id={idx}, normal page"

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--port",default=8090,type=int)
    arg = parser.parse_args()
    app.run(host="127.0.0.1",port=arg.port,debug=False)
