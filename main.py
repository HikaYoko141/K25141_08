from flask import Flask, request, render_template
import random # ランダムデータ作成のためのライブラリ
from datetime import datetime

app = Flask(__name__)

# 1. プロジェクトのトップ（じゃんけんアプリや、課題のアプリへのリンクを配置するだけ）
@app.route('/')
def index():
    return render_template('index.html')


# 2. じゃんけんアプリの入力フォーム
@app.route('/janken')
def janken():
    # じゃんけんの入力画面のテンプレートを呼び出し
    return render_template('janken_form.html')


# 3. じゃんけんデータ送信先とじゃんけん結果表示画面
@app.route('/janken/play', methods=["POST"])
def janken_play():

    # <input type="text" id="your_name" name="name">
    name = request.form.get("name")
    if not name:
        name = "名無しさん"
    
    # <input type="radio" id="hand_rock" value="rock" name="hand">
    # <input type="radio" id="hand_scissor" value="scissor" name="hand">
    # <input type="radio" id="hand_paper" value="paper" name="hand">
    hand = request.form.get("hand", None)
    is_settai = request.form.get("is_settai")

    # リストの中からランダムに選ぶ
    cpu = random.choice(["rock", "scissor", "paper"])
    # 接待モードの場合、CPUは必ず負ける手を出す
    if is_settai == "on":
        if hand == "rock":
            cpu = "scissor"
        elif hand == "scissor":
            cpu = "paper"
        elif hand == "paper":
            cpu = "rock"
        else:
            cpu = random.choice(["rock", "scissor", "paper"])
    else:
        # 通常モードの場合はランダムに選ぶ
        cpu = random.choice(["rock", "scissor", "paper"])

    # じゃんけん処理
    if hand == cpu:
        result_message = "あいこ"
        is_win = False
    else:
        if hand == "rock":
            if cpu == "scissor":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "scissor":
            if cpu == "paper":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        elif hand == "paper":
            if cpu == "rock":
                result_message = "{}の勝ち".format(name)
                is_win = True
            else:
                result_message = "{}の負け".format(name)
        else:
            result_message = "後出しはダメです。"

    # 渡したいデータを先に定義しておいてもいいし、テンプレートを先に作っておいても良い
    return render_template('janken_play.html',
                           result_message=result_message,
                           name=name,
                           hand=hand,
                           cpu=cpu,
                           is_win=is_win)


# 4. 占いアプリの入力画面
@app.route('/uranai')
def uranai():
    return render_template('uranai_form.html')


# 5. 占い結果の計算と表示
@app.route('/uranai/play', methods=["POST"])
def uranai_play():

    # フォームから名前と誕生日を取得
    name = request.form.get("name")
    birthday_str = request.form.get("birthday")

    # 入力不備がある場合
    if not name or not name.strip() or not birthday_str:
        rank = 1
        result_message = "入力不備で占えませんでした"

    else:
        try:
            # 今日の日付をYYYYMMDDの整数に変換
            today_int = int(datetime.now().strftime("%Y%m%d"))

            # 誕生日をYYYYMMDDの整数に変換
            birth_date = datetime.strptime(birthday_str, "%Y-%m-%d")
            birth_int = int(birth_date.strftime("%Y%m%d"))

            # 今日の日付と誕生日の差を計算
            diff = abs(today_int - birth_int)

            # 順位を計算
            results_table = [5, 1, 3, 2, 4]
            index = (diff * len(name)) % 5
            rank = results_table[index]

            # 順位ごとのメッセージ
            messages = {
                1: "今日は最高の運勢！新しいことに挑戦してみよう！",
                2: "今日は良いことがありそう。積極的に行動しよう！",
                3: "落ち着いて過ごすと良い一日になりそう。",
                4: "焦らず自分のペースで進めていこう。",
                5: "今日は慎重に行動すると良さそう。"
            }

            result_message = messages[rank]

        except ValueError:
            rank = 1
            result_message = "入力不備で占えませんでした"

    # 占い結果画面を表示
    return render_template(
        "uranai_play.html",
        name=name,
        birthday=birthday_str,
        rank=rank,
        result_message=result_message
    )


if __name__ == '__main__':
    # portは適宜書き換えてください
    app.run(host="0.0.0.0", port=8888, debug=True)