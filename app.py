import os
import asyncio
from flask import Flask, render_template, request, send_from_directory
import edge_tts

app = Flask(__name__)

# آڈیو سیو کرنے کے لیے فولڈر
AUDIO_FOLDER = os.path.join('static', 'audio')
os.makedirs(AUDIO_FOLDER, exist_ok=True)

# 10 مختلف اوریجنل اور نیچرل آوازوں کی فہرست (اردو، ہندی/اردو مکس، انگلش)
VOICES = {
    "1": {"name": "اردو - لڑکا (اسد - نیچرل)", "voice": "ur-PK-AsadNeural"},
    "2": {"name": "اردو - لڑکی (عظمیٰ - نیچرل)", "voice": "ur-PK-UzmaNeural"},
    "3": {"name": "اردو/ہندی - لڑکا (مادھو)", "voice": "hi-IN-MadhurNeural"},
    "4": {"name": "اردو/ہندی - لڑکی (سویرا)", "voice": "hi-IN-SwaraNeural"},
    "5": {"name": "انگلش - میل (برائن - امریکی)", "voice": "en-US-BrianNeural"},
    "6": {"name": "انگلش - فی میل (ایما - امریکی)", "voice": "en-US-EmmaNeural"},
    "7": {"name": "انگلش - فی میل (اینا - بچی کی آواز)", "voice": "en-US-AnaNeural"},
    "8": {"name": "انگلش - میل (گیائے - برطانوی)", "voice": "en-GB-RyanNeural"},
    "9": {"name": "انگلش - فی میل (سونا - برطانوی)", "voice": "en-GB-SoniaNeural"},
    "10": {"name": "انگلش - میل (ولیم - آسٹریلین)", "voice": "en-AU-WilliamNeural"}
}

async def generate_speech(text, voice_code, output_file):
    communicate = edge_tts.Communicate(text, voice_code)
    await communicate.save(output_file)

@app.route('/', methods=['GET', 'POST'])
def index():
    audio_file = None
    if request.method == 'POST':
        text = request.form.get('text')
        voice_option = request.form.get('voice_option')
        
        if text and voice_option in VOICES:
            selected_voice = VOICES[voice_option]['voice']
            file_name = "zain_voice_output.mp3"
            file_path = os.path.join(AUDIO_FOLDER, file_name)
            
            # آڈیو جنریٹ کریں
            asyncio.run(generate_speech(text, selected_voice, file_path))
            audio_file = file_name

    return render_template('index.html', voices=VOICES, audio_file=audio_file)

@app.route('/download/<filename>')
def download_file(filename):
    return send_from_directory(AUDIO_FOLDER, filename, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
