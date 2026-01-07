from flask import Flask, render_template, request, jsonify
from googletrans import Translator, LANGUAGES
import asyncio

app = Flask(__name__)

translator = Translator()

# Create a single global event loop (instead of calling asyncio.run each time)
loop = asyncio.new_event_loop()
asyncio.set_event_loop(loop)

@app.route('/')
def index():
    source_languages = LANGUAGES.items()
    target_languages = LANGUAGES.items()
    return render_template(
        'index.html',
        source_languages=source_languages,
        target_languages=target_languages
    )

@app.route('/translate', methods=['POST'])
def translate():
    text = request.form['text']
    src = request.form['source_language']
    dest = request.form['target_language']

    if not text.strip():
        return jsonify({'translation': 'Please enter some text to translate.'})

    try:
        result = translator.translate(text, src=src, dest=dest)

        # If it’s async, run in the persistent loop
        if asyncio.iscoroutine(result):
            result = loop.run_until_complete(result)

        return jsonify({'translation': result.text})
    except Exception as e:
        return jsonify({'translation': f'Error: {str(e)}'})

if __name__ == '__main__':
    app.run(debug=True)
