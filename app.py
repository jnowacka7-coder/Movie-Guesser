from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "quiz-secret-key"

movies = [
    ("A teenager gets bitten by an insect, refuses therapy and destroys public property to impress one girl", "Spider-Man"),
    ("A billionaire in a bat suit devotes his fortune to fight a green-haired bully", "Batman"),
    ("An astronaut who went to cry in space but it turned out, that he was behind a bookshelf all this time", "Interstellar"),
    ("A man who hates his job starts a support group for punching strangers, accidentally invents domestic terrorism, and argues with himself about furniture", "Fight Club"),
    ("Two people fall in love on a boat that was famously very bad at not sinking. Also, there's the door", "Titanic"),
    ("A man accidentally succeeds at everything while running a lot", "Forrest Gump"),
    ("A grumpy green guy rescues a princess to get strangers off his lawn", "Shrek"),
    ("Humans destroy planet earth, leave, and need a trash-collecting robot to remind them how legs work", "Wall-e"),
    ("One guy slowly realizes his entire life is a TV show and everyone he knows is really bad at acting", "The Truman Show"),
]

@app.route('/', methods=['GET', 'POST'])
def home():
    if 'index' not in session:
        session['index'] = 0

    index = session['index']

    # quiz finished
    if index >= len(movies):
        return render_template(
            "index.html",
            message="🎉 Quiz finished, congrats! 🏆",
            feedback="",
            finished=True
        )

    description, correct_answer = movies[index]
    feedback = session.pop('feedback', '')

    if request.method == 'POST':
        user_guess = request.form['guess']
        user_guess = user_guess.lower().replace(" ", "").replace("-", "")

        normalized_answer = correct_answer.lower().replace(" ", "").replace("-", "")

        if user_guess == normalized_answer:
            session['index'] += 1
            return redirect(url_for('home'))
        else:
            session['feedback'] = "Not really. Try again!"
            return redirect(url_for('home'))

        return redirect(url_for('home'))

    return render_template(
        "index.html",
        message=description,
        feedback=feedback,
        finished=False
    )

@app.route('/reset')
def reset():
    global current_index
    current_index = 0
    session.clear()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)